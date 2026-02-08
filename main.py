from football_manager import cli


def main():
    try:
        cli.run_interactive()
    except KeyboardInterrupt:
        print("\nExiting.")


if __name__ == "__main__":
    main()
