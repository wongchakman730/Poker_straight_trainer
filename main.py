import sys

if __name__ == "__main__":
    if "--web" in sys.argv:
        from web.app import run_web
        run_web()
    else:
        from cli.app import run_quiz
        run_quiz()
