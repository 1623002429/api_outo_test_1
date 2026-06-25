# 接口自动化测试框架

基于 `requests + pytest + allure + log + 断言` 搭建，包含以下示例模块：

- **主题管理**：完整 CRUD 链路（创建/查询/编辑/创建子主题/删除子主题/删除主题）
- **InoAI 接口**：插件市场、MCP 插件、JSON-RPC 运行时、IdP 身份认证等接口（28 条用例）
- **指标字典**：复合指标、派生指标、原子指标的创建用例

## 目录说明

- `config/config.yaml`：环境、域名、headers、超时等配置（支持 test/inoai 双环境）。
- `data/`：YAML 测试数据文件。
  - `topic_domain.yaml`：主题管理模块测试数据。
  - `inoai_apis.yaml`：InoAI 接口测试数据。
  - `fh_index_dictionary.yaml`：复合指标字典测试数据。
  - `ps_index_dictionary.yaml`：派生指标字典测试数据。
  - `yz_index_dictionary.yaml`：原子指标字典测试数据。
- `common/request_client.py`：统一请求封装，自动写日志并附加 Allure 请求/响应。
- `common/context.py`：上下接口关联数据保存，例如 `domainId`、`_token`、`domainName`。
- `common/assert_util.py`：状态码、JSONPath、文本、空响应断言。
- `tests/`：按模块组织的测试文件。
  - `test_topic/`：主题管理测试。
  - `test_inoai/`：InoAI 接口测试。
  - `test_fh_index/`：复合指标字典测试。
  - `test_ps_index/`：派生指标字典测试。
  - `test_yz_index/`：原子指标字典测试。
- `logs/api_test.log`：运行日志。
- `reports/allure-results`：Allure 原始结果。
- `reports/allure-report`：Allure HTML 报告。

## 安装依赖

```powershell
pip install -r requirements.txt
```

Allure 报告需要本机安装 Allure 命令行工具，并配置到 `PATH`。

## 配置鉴权

建议把真实鉴权信息放到环境变量，避免写死在代码里：

```powershell
$env:DAAS_AUTHORIZATION="Bearer 你的token"
```

如果你原来的 `DAAS.T_headers.headers` 里不是 `Authorization`，可以直接修改 `config/config.yaml` 的 `headers`。

## 环境切换

修改 `config/config.yaml` 顶部的 `env` 字段：

```yaml
env: test     # DAAS 测试环境
# env: inoai  # InoAI 生产环境
```

## 执行测试

```powershell
pytest
```

只执行主题管理：

```powershell
pytest -m topic
```

只执行 InoAI 接口：

```powershell
pytest -m inoai
```

只执行指标字典：

```powershell
pytest -m index
```

按关键字执行：

```powershell
pytest -k 创建主题
```

生成 Allure 报告：

```powershell
allure generate reports/allure-results -o reports/allure-report --clean
```

临时打开报告：

```powershell
allure serve reports/allure-results
```

也可以使用脚本：

```powershell
.\scripts\run_tests.ps1
.\scripts\run_tests.ps1 -Keyword topic -ServeReport
```

## 上下接口关联

在 YAML 的 `extract` 中配置 JSONPath，把响应字段保存到上下文：

```yaml
extract:
  domain_id: $.domainId
  domain_name: $.domainName
```

后续接口用 `${ctx.domain_id}`、`${ctx.domain_name}` 引用：

```yaml
json:
  parentId: ${ctx.domain_id}
  parentName: ${ctx.domain_name}
```

运行时数据会保存到 `data/runtime_context.json`，方便排查。

## 跳过用例

在数据文件中设置：

```yaml
skip: true
skip_reason: 暂未联调完成
```

## 新增模块

1. 在 `data/` 下新建模块 YAML，例如 `data/user.yaml`。
2. 在 `tests/` 下新建测试文件，例如 `tests/test_user/test_user.py`。
3. 复用 `api_client`、`render`、`assert_response`、`extract_to_context` 即可。

## 快速验证

运行验证脚本查看 InoAI 接口用例概览：

```powershell
python ../_verify.py
```
