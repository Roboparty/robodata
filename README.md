# RoboData

RoboData is a web-based platform for robot teleoperation data collection and management. The client includes a React frontend and a Python backend.

## Prerequisites

- Python 3.10+, [uv](https://docs.astral.sh/uv/), Node.js 24+, and pnpm
- [roboparty_teleop](https://github.com/Roboparty/roboparty_teleop), cloned alongside this repository:

```text
work/
├── robodata/
└── roboparty_teleop/
```

For a different directory layout, set `RP_TELEOP_DIR` to the absolute path of `roboparty_teleop/rp_teleop`. The external source is required in mock mode as well.

```bash
export RP_TELEOP_DIR=/absolute/path/to/roboparty_teleop/rp_teleop
```

## Start the Client

Run these commands from the `robodata` repository root:

```bash
(cd client/backend && uv sync --locked)
(cd client/frontend/web && pnpm install --frozen-lockfile && pnpm run build)
(cd client/backend && uv run rp-app --mock --port 8090)
```

Open [http://127.0.0.1:8090](http://127.0.0.1:8090) and sign in with `admin` / `admin`. Set `RP_APP_ADMIN_PASSWORD` before deployment to change the default password.

For frontend development, keep the backend running and start Vite in another terminal:

```bash
(cd client/frontend/web && pnpm dev)
```

The development server is available at [http://127.0.0.1:5173](http://127.0.0.1:5173).

For a configured robot environment, omit `--mock` to start in hardware mode:

```bash
(cd client/backend && uv run rp-app --port 8090)
```
