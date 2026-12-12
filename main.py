"""The honest restart-required popup, arriving exactly when forty
unsaved tabs are open and refusing to say which ones survive.
"""

import os

LINE = (
    "Restart required now, not later: yes, I see your 40 unsaved tabs, "
    "and no, I will not be taking questions about which ones survive."
)


def restart_popup() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 130 characters, 40 tabs at risk


if __name__ == "__main__":
    restart_popup()
