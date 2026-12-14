import os

# One line, one specific moment: standup, a feature cancelled in March,
# and the status Jira does not offer.
LINE = (
    "In standup you asked why the feature you cancelled in March isn't shipped "
    "— I said 'blocked' because 'haunted by your decisions' isn't a Jira status."
)
assert len(LINE) <= 200, len(LINE)


def main():
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
