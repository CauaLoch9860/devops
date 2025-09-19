describe('Teste E2E de Login', () => {
  it('Acessa a página e valida título', () => {
    cy.visit('https://example.com')   // muda para sua aplicação se quiser
    cy.title().should('include', 'Example Domain')
  })

  // Exemplo de teste de formulário
  // it('Faz login com usuário e senha válidos', () => {
  //   cy.visit('http://localhost:3000/login')
  //   cy.get('input[name="username"]').type('admin')
  //   cy.get('input[name="password"]').type('123456')
  //   cy.get('button[type="submit"]').click()
  //   cy.url().should('include', '/dashboard')
  // })
})
