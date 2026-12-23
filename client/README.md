# RoboData Client

The client provides the frontend and backend for robot data collection. The backend serves the built frontend and manages the external teleoperation runtime.

## Prerequisites

- Python 3.10 or later, [uv](https://docs.astral.sh/uv/), Node.js 24, and pnpm.
- A complete [roboparty_teleop](https://github.com/Roboparty/roboparty_teleop) checkout alongside this repository. Its `scripts/` and `interfaces/` directories are required for hardware recording. The runtime source is also required for mock mode, backend tests, and API type generation.

```text
work/
├── robodata/
└── roboparty_teleop/
    └── rp_teleop/
```

For another directory layout, set the runtime path before starting the backend, running tests, or generating types.

```bash
export RP_TELEOP_DIR=/absolute/path/to/roboparty_teleop/rp_teleop
```

## Start the client

Run each command from the repository root. Install dependencies and build the frontend on first use and after frontend changes.

```bash
(cd client/backend && uv sync --locked)
(cd client/frontend/web && pnpm install --frozen-lockfile && pnpm run build)
(cd client/backend && uv run rp-app --mock --port 8090)
```

Open [http://127.0.0.1:8090](http://127.0.0.1:8090) and sign in with `admin` / `admin`. Set `RP_APP_ADMIN_PASSWORD` before deployment to change the default password.

For frontend development, keep the backend running and start Vite in another terminal.

```bash
(cd client/frontend/web && pnpm dev)
```

The development server is available at [http://127.0.0.1:5173](http://127.0.0.1:5173).

## Local task source

A remote task management service is not yet available. In the Tasks page, select **Sync** to create the local administrator's two-segment experience task. Task selection, collection, acceptance, batch closeout, transfer, quality control, and archiving follow the normal workflow. Subsequent syncs and restarts preserve the task and its progress.

Hardware and mock modes use this task by default. Mock mode also provides simulated hardware and sample data. Set `RP_TASK_SOURCE=mock` to use the eight-task development fixture. Hardware mode does not create sample recordings, but the Data page shows existing recordings from configured directories and the database. The shared status bar's “待录制” status indicates that the device is idle.

## Hardware mode

Configure the hardware environment and passwordless SSH access to the robot before starting the client without `--mock`.

```bash
(cd client/backend && uv run rp-app --port 8090)
```

Before collection, secure or support the robot, clear its operating area, and verify that the emergency stop is available. When using EGO, disconnect its USB cable before power-on and reconnect it only after the onboard system has started, before starting camera capture.

Connect and wear PN-Link, and connect DJ06 over Bluetooth before starting teleoperation if used. For PICO, calibrate trackers in the headset. The Capture page can start PC Service and show its connection address. Device procedures are in `docs/PNLINK_SOP_ZH.md` and `docs/PICO_SOP_ZH.md` in the external `rp_teleop` directory.

Complete the capture preparation checklist in the application, including onboard services, robot enablement and safety checks, device connection, calibration, and preview. Let the backend start teleoperation and do not run the upstream standalone teleoperation program at the same time. Follow the RoboData collection sequence, which differs from the upstream SOP. Start following and confirm the robot responds before recording. Stop recording when the task ends, then promptly return to the initial pose. Wait for the final recording result before acceptance.
