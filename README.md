# Custom Discord Rich Presence

A simple Python script that allows you to display a custom Discord Rich Presence on your profile.

The script uses `pypresence` to connect to Discord RPC and display custom activity information.

## Features

- Custom activity details
- Custom state text
- Custom large image
- Custom image tooltip
- Persistent Rich Presence
- Lightweight Python script

## Requirements

- Python 3.8+
- Discord Desktop Application
- A Discord Application ID
- `pypresence`

## Installation

Install the required package:

```bash
pip install pypresence
```

Clone the repository:

```bash
git clone https://github.com/ValencyLG/Discord-Activity.git
```

Navigate to the project folder:

```bash
cd YOUR-REPOSITORY
```

## Configuration

1. Visit the [Discord Developer Portal](https://discord.com/developers/applications).
2. Create a new application.
3. Copy the Application ID.
4. Open the Python script.
5. Paste your Application ID into `CLIENT_ID`.
6. Customize the activity text and image settings.

## Usage

Run the script:

```bash
python main.py
```

Keep the script running to maintain your Rich Presence.

## Notes

- Discord Desktop must be running.
- The script must remain running while you want the Rich Presence to stay active.
- Large images must be uploaded to your Discord application's Rich Presence Art Assets.
- Changes to your application assets may take time to appear.

## Author

Valency
