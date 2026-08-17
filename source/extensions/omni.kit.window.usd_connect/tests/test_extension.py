# SPDX-FileCopyrightText: Copyright (c) 2024 NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: LicenseRef-NvidiaProprietary
#
# NVIDIA CORPORATION, its affiliates and licensors retain all intellectual
# property and proprietary rights in and to this material, related
# documentation and any modifications thereto. Any use, reproduction,
# disclosure or distribution of this material and related documentation
# without an express license agreement from NVIDIA CORPORATION or
# its affiliates is strictly prohibited.

import unittest
from unittest.mock import MagicMock, patch

from omni.kit.window.usd_connect.extension import UsdConnectExtension


class TestUsdConnectExtension(unittest.TestCase):
    def test_hide_uncreated_window_does_not_crash(self):
        ext = UsdConnectExtension()
        ext._window = None
        # This used to raise AttributeError.
        ext._show_window(False)
        self.assertIsNone(ext._window)

    def test_show_creates_window_when_none(self):
        ext = UsdConnectExtension()
        with patch(
            "omni.kit.window.usd_connect.extension.AttributeConnectionWindow"
        ) as MockWindow:
            ext._show_window(True)
            MockWindow.assert_called_once()
            self.assertIs(ext._window, MockWindow.return_value)

    def test_show_restores_existing_window(self):
        ext = UsdConnectExtension()
        ext._window = MagicMock()
        ext._show_window(True)
        self.assertTrue(ext._window.visible)

    def test_hide_existing_window_sets_invisible(self):
        ext = UsdConnectExtension()
        ext._window = MagicMock()
        ext._show_window(False)
        self.assertFalse(ext._window.visible)


