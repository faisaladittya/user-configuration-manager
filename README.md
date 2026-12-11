# User Configuration Manager

A Python utility for managing user settings (`add_setting`, `update_setting`, `delete_setting`, and `view_settings`) with case-normalized keys and values.

## Functions
- `add_setting(settings, (key, value))` — Adds a new lowercase setting if the key does not already exist.
- `update_setting(settings, (key, value))` — Updates an existing setting's value in lowercase.
- `delete_setting(settings, key)` — Deletes a setting by lowercase key if present.
- `view_settings(settings)` — Returns formatted settings starting with `Current User Settings:` and ending with a newline, or `No settings available.` when empty.

## Usage
```bash
python user_configuration_manager.py
```
