# RoboData

数据采集与管理平台，包含 Python 后端与 React 网页前端。本仓库保存应用实现、测试、构建配置和必要运行资源。设计、原型及开发过程文档在独立的私有开发仓库维护。

## 工程布局

```text
client/
├── backend/
│   ├── src/rp_app/
│   ├── tests/
│   ├── pyproject.toml
│   └── uv.lock
└── frontend/
    ├── assets/                 # 字体、字体许可证与标识
    └── web/
        ├── src/
        ├── tests/
        ├── package.json
        └── pnpm-lock.yaml
```

## 环境与外部运行时

构建和开发需要 Python 3.10+、uv、Node.js 24 与 pnpm。

当前实现依赖外部 `roboparty_teleop` 仓库中的遥操、录制传输、回放处理和 ROS 支持。兼容基线为外部仓库提交 `81ab7294234a44adee863a9764228ba84d3f7033`。升级后需重新验证接口、配置和录制文件格式。

默认目录布局如下。

```text
work/
├── robodata/client/
└── roboparty_teleop/
    ├── rp_teleop/
    ├── scripts/
    └── interfaces/
```

目录布局不同时，在启动后端、运行测试和生成接口类型的终端显式指定路径。

```bash
export RP_TELEOP_DIR=/absolute/path/to/roboparty_teleop/rp_teleop
```

请保留外部仓库完整布局。模拟模式、后端测试与接口类型生成也需要外部传输规则源码。真机遥操使用外部工程的 `.venv`，回放使用 `.venv-replay` 与外部脚本，标定图片来自外部运行时的 `docs/assets/pnlink_sop/`。应用不会自动读取 `.env` 文件。

## 安装、构建与模拟启动

以下命令均从本仓库根目录执行。

```bash
(cd client/backend && uv sync --locked)
(cd client/frontend/web && pnpm install --frozen-lockfile && pnpm run build)
(cd client/backend && uv run rp-app --mock --port 8090)
```

浏览器访问 `http://127.0.0.1:8090`。默认本地账户为 `admin`，初始密码为 `admin`。部署时设置 `RP_APP_ADMIN_PASSWORD` 为独立密码，避免将默认配置暴露到不受信任网络。

模拟模式使用独立的数据目录。需要任务开发夹具时，设置 `RP_TASK_SOURCE=mock`。

## 真机运行准备

采集电脑需准备 ROS 2 Humble、外部遥操环境、rsync 和到机器人的 SSH 密钥认证及 known_hosts。机器人端需完成对应驱动、录制服务和 ROS 环境部署。运行前确认设备、标定、网络与安全停止机制可用。

首次使用或接口更新后，在具备 ROS 接口构建依赖的采集电脑执行以下命令。

```bash
(cd "$RP_TELEOP_DIR/.." && bash scripts/build_capture_interfaces.sh)
```

默认接口安装在外部仓库的 `install/capture_interfaces/`。自定义安装位置时显式指定环境脚本。

```bash
export CAPTURE_SETUP=/absolute/path/to/install/capture_interfaces/setup.bash
(cd client/backend && uv run rp-app --port 8090)
```

模拟模式无需安装 ROS 接口。请勿同时运行多个操作同一机器人或同一状态库的后端实例。

## 常用配置

| 环境变量 | 作用 |
| --- | --- |
| `RP_TELEOP_DIR` | 外部 `rp_teleop` 目录 |
| `RP_APP_HOST` / `RP_APP_PORT` | 后端监听地址与端口，默认 `127.0.0.1` / `8090` |
| `RP_APP_ALLOW_LAN` | 设为 `1` 允许非回环地址访问，开放前需核对认证和网络边界 |
| `RP_APP_ADMIN_PASSWORD` | 内置管理员密码 |
| `RP_APP_DATA_DIR` | SQLite、运行日志和配置覆盖层所在目录 |
| `RP_LOCAL_RECORDINGS_DIR` | 本地录制数据根目录 |
| `CAPTURE_SETUP` | 本机 ROS 录制接口环境脚本 |
| `RP_TASK_SOURCE` | 任务来源，开发夹具可使用 `mock` |

默认真机状态保存在 `client/backend/data/production/`，模拟状态保存在 `client/backend/data/mock/`。运行数据、依赖环境、缓存和构建产物不提交到源码仓库。

## 验证与开发

以下命令从本仓库根目录执行。

```bash
(cd client/backend && uv run pytest -q)
(cd client/frontend/web && pnpm test)
(cd client/frontend/web && pnpm run build)
(cd client/frontend/web && pnpm run gen:types)
```

前端开发时先启动后端，再执行以下命令，通过 `http://127.0.0.1:5173` 访问。

```bash
(cd client/frontend/web && pnpm dev)
```

接口 schemas 和生成的 TypeScript 类型随源码维护。数据页 `src/features/data/data.css` 的原型输入与生成脚本保存在私有开发仓库，更新时从该仓库重新生成并同步结果。
