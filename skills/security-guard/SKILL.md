# Security Guard

扫描当前项目或指定文件，检测数据安全风险并给出修复建议。

## Trigger

Use this skill when the user asks to:
- 检查数据安全 / 安全扫描
- 查找密钥、密码、token 泄露
- 审计代码安全性
- 保护隐私数据
- /security-guard

## Instructions

### Step 1 — 扫描敏感信息泄露

搜索以下高风险模式（使用 Grep 工具）：

**密钥 & Token：**
- `(?i)(api[_-]?key|apikey)\s*[:=]\s*['"]?[A-Za-z0-9+/]{20,}`
- `(?i)(secret|token|password|passwd|pwd)\s*[:=]\s*['"]?\S{8,}`
- `sk-[A-Za-z0-9]{20,}` (OpenAI key)
- `AKIA[0-9A-Z]{16}` (AWS Access Key)
- `ghp_[A-Za-z0-9]{36}` (GitHub token)
- `xoxb-|xoxp-` (Slack token)

**数据库连接串：**
- `(?i)(mongodb|mysql|postgres|redis):\/\/[^:]+:[^@]+@`
- `(?i)connection.?string\s*[:=]`

**私钥文件：**
- `-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----`

**硬编码 IP / 内网地址：**
- `192\.168\.|10\.\d+\.\d+\.|172\.(1[6-9]|2\d|3[01])\.`

### Step 2 — 检查 .gitignore 保护

```bash
cat .gitignore 2>/dev/null
```

验证以下文件是否被忽略：
- `.env` / `.env.*`
- `*.pem` / `*.key` / `*.p12`
- `secrets.json` / `credentials.json`
- `*.sqlite` / `*.db`

如果 `.gitignore` 缺失或不完整，生成推荐内容。

### Step 3 — 检查文件权限（仅 macOS/Linux）

```bash
find . -name "*.pem" -o -name "*.key" -o -name "*.env" | xargs ls -la 2>/dev/null
```

私钥文件权限应为 `600`，不应为 `644` 或 `777`。

### Step 4 — 输出安全报告

格式如下：

```
## 🔒 安全扫描报告

### 🚨 高危问题
- [文件:行号] 发现硬编码 API Key: `sk-abc...`
  → 建议：移至环境变量，从代码中删除

### ⚠️ 中危问题
- .gitignore 缺少 `.env` 保护
  → 建议：添加 `.env` 到 .gitignore

### ℹ️ 低危提示
- 发现内网 IP 192.168.1.1（如为配置文件可忽略）

### ✅ 通过检查
- 未发现私钥文件
- 数据库连接串安全
```

### Step 5 — 提供修复

对每个高危问题，提供：
1. 具体的修复代码（用环境变量替换硬编码值）
2. 对应的 `.env` 示例
3. 如何从 git 历史中清除敏感数据（如适用）

询问用户是否需要自动修复。

## Example Usage

/security-guard
/security-guard src/config.js
/security-guard --full（扫描整个项目）
