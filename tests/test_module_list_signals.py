from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from main import StarshipConfigurator


@pytest.mark.parametrize("interrupt", [KeyboardInterrupt, SystemExit])
def test_module_list_refresh_preserves_interrupts(interrupt):
    module_list = Mock()
    module_list.currentRowChanged.disconnect.side_effect = interrupt
    window = SimpleNamespace(module_list=module_list)

    with pytest.raises(interrupt):
        StarshipConfigurator._update_module_list(window)

    module_list.clear.assert_not_called()


def test_module_list_refresh_disconnects_both_signals():
    module_list = Mock()
    module_list.currentRowChanged.disconnect.side_effect = TypeError
    category = Mock()
    category.currentText.return_value = "Active Modules"
    search = Mock()
    search.text.return_value = ""
    window = SimpleNamespace(
        module_list=module_list,
        category_combo=category,
        module_search=search,
        config_data={},
        _on_module_selected=Mock(),
        _on_module_checkbox_changed=Mock(),
    )

    StarshipConfigurator._update_module_list(window)

    module_list.itemChanged.disconnect.assert_called_once_with()
    module_list.clear.assert_called_once_with()
