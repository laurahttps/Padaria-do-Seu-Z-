const API_URL = "http://127.0.0.1:8000";

const formulario = document.querySelector("#formPedido");

formulario.addEventListener("submit", async (evento) => {
  evento.preventDefault();

  const dados = Object.fromEntries(new FormData(formulario));

  const pedido = {
    nome_completo: dados.nomeCompleto,
    telefone: dados.telefone || null,
    email: dados.email,
    tipo_pedido: dados.tipoPedido,
    sabor: dados.sabor || null,
    tamanho: dados.tamanho || null,
    data_entrega: dados.dataEntrega,
    observacoes: dados.observacoes.trim() || null,
    orcamento: dados.orcamento ? Number(dados.orcamento) : null,
  };

  try {
    const resposta = await fetch(`${API_URL}/pedidos`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(pedido),
    });

    if (!resposta.ok) {
      const erro = await resposta.json();
      alert("Não foi possível enviar: " + JSON.stringify(erro.detail));
      return;
    }

    const criado = await resposta.json();
    alert(`Pedido nº ${criado.id} recebido! Obrigado, ${criado.nome_completo}.`);
    formulario.reset();
  } catch {
    alert("A API está desligada. Rode o servidor e tente de novo.");
  }
});
