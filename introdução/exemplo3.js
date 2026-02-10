//Estrutura de Dados

//condicionais (If Else // Switch Case)

//IF - ELSE

var precoProduto = 150;
// se preço do produto >= 100 - desconto de 10%
if (precoProduto>=100){
    console.log("Valor a Pagar: "+(precoProduto*0.9));
}else{ 
    console.log("Valor a Pagar: "+(precoProduto));
}

// condicional Intermediária (else if)
// se preco > 200 15% des// preco >100 10% dec //

if (precoProduto >= 200){
    console.log("Valor do produto: "+(precoProduto*0.85))
} else if (precoProduto >= 100){
    console.log("Valor do produto: "+(precoProduto*0.90))
} else {
    console.log("Valor do produto: "+precoProduto)
}

//Switch Case
var mes = 4;
switch(mes){
    case 1:
        console.log ("Janeiro");
        break;
    case 2:
        console.log("Fevereiro");
        break;
    case 3:
        console.log("Março");
        break;
    case 4:
        console.log("Abril");
        break;
    default:
        console.log("outro Mês");
        break;
}

//Estrutura de Repetição (For While)

//For (Contáveis)
for(let i=0; i<=100;i++){
    console.log(i);
}

//while (Incontáveis)
var continuar = true;
var numEscolhido = 3;
var contador = 0;
while(continuar){ //enquanto continuar for verdadeiro, continua o loop
    contador++;//incremento do contador
    let numeroSorteado = Math.round(Math.random()*10);
    if(numeroSorteado == numEscolhido){
        continuar = false;
        console.log("Acertou Miseravi");
        console.log("Tentativas = "+contador);
    }
}

//funções (function)
//ações especificas que podem ser chamadadas a qualquer momento dentro do codigo

function ola (nome){ //função com retorno
    return "Olá,"+nome;
}

function hello (nome){ //function void
    console.log("hello, "+nome);
}

//chamando as function
console.log(ola("Diogo"));

hello("Diogo");

//explicando o math
//random ( sortear um numero entre 0 e 1)
//exemplo: 0.954321 / 0.23456 / 0.65432
//Math Round - Arredonda para o número para um inteiro