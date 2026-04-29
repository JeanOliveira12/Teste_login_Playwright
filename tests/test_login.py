from pages.login_page import LoginPage

def test_login_sucesso(page):
    login = LoginPage(page)

    login.acessar()
    login.preencher_nome("student")
    login.preencher_senha("Password123")
    login.clicar_login()

    assert login.login_sucesso()

def test_login_invalido(page):
    login = LoginPage(page)

    login.acessar()
    login.preencher_nome("errado")
    login.preencher_senha("errado")
    login.clicar_login()

    assert login.mensagem_erro()