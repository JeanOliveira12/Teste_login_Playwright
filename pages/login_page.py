class LoginPage:
    def __init__(self, page):
        self.page = page

    def acessar(self):
        self.page.goto("https://practicetestautomation.com/practice-test-login/")

    def preencher_nome(self, nome):
        self.page.fill("#username", nome)

    def preencher_senha(self, senha):
        self.page.fill("#password", senha)

    def clicar_login(self):
        self.page.wait_for_load_state("domcontentloaded")
        self.page.get_by_role("button", name="Submit").click()

    def login_sucesso(self):
        return self.page.locator("text=Logged In Successfully").is_visible()

    def mensagem_erro(self):
        return self.page.locator("#error").is_visible()