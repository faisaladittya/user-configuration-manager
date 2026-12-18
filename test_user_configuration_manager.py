import unittest

from user_configuration_manager import (
    add_setting,
    delete_setting,
    update_setting,
    view_settings,
)


class TestUserConfigurationManager(unittest.TestCase):
    def setUp(self):
        self.settings = {"theme": "dark", "language": "english"}

    def test_add_new_setting(self):
        result = add_setting(self.settings, ("Notifications", "Enabled"))
        self.assertEqual(
            result,
            "Setting 'notifications' added with value 'enabled' successfully!",
        )
        self.assertEqual(self.settings["notifications"], "enabled")

    def test_add_existing_setting_is_rejected(self):
        result = add_setting(self.settings, ("theme", "light"))
        self.assertIn("already exists", result)
        self.assertEqual(self.settings["theme"], "dark")

    def test_update_existing_setting(self):
        result = update_setting(self.settings, ("Theme", "Light"))
        self.assertEqual(result, "Setting 'theme' updated to 'light' successfully!")
        self.assertEqual(self.settings["theme"], "light")

    def test_update_missing_setting_is_rejected(self):
        result = update_setting(self.settings, ("volume", "high"))
        self.assertIn("does not exist", result)
        self.assertNotIn("volume", self.settings)

    def test_delete_existing_setting(self):
        result = delete_setting(self.settings, "THEME")
        self.assertEqual(result, "Setting 'theme' deleted successfully!")
        self.assertNotIn("theme", self.settings)

    def test_delete_missing_setting(self):
        self.assertEqual(delete_setting(self.settings, "volume"), "Setting not found!")

    def test_view_settings(self):
        result = view_settings(self.settings)
        self.assertIn("Current User Settings:", result)
        self.assertIn("Theme: dark", result)
        self.assertIn("Language: english", result)

    def test_view_empty_settings(self):
        self.assertEqual(view_settings({}), "No settings available.")


if __name__ == "__main__":
    unittest.main()
