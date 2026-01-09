//ESERCIZIO 4: Funzione per gestire la prenotazione di posti per un evento
const bookButton = document.getElementById("book-button");

if(bookButton){
    bookButton.addEventListener('click', () => {
        // 'this' in una arrow function non si riferisce all'elemento. Usiamo 'bookButton' direttamente.
        const eventCode = bookButton.dataset.eventCode;

        fetch('/api/book/' + eventCode, {
            method: 'POST',
        }).then(response => response.json()).then(data => {
                if(data.success === true){
                    //Se la prenotazione ha successo
                    // Usiamo innerHTML per preservare il tag <strong> e leggiamo la chiave 'new_places' dalla risposta
                    document.getElementById('available-places').innerHTML = `<strong>Posti Disponibili:</strong> ${data.new_places}`;
                    document.getElementById('message').textContent = data.message; // Usiamo il messaggio dal server
                }
                else {
                    //Se fallisce, mostriamo il messaggio di errore restituito dal server
                    document.getElementById('message').textContent = 'ERRORE: ' + data.message;
                }
        })
    })
}