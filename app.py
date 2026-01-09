from flask import Flask, render_template, jsonify, request
import csv
import os
    
app = Flask(__name__)

# ESERCIZIO 1
def load_events():
    """Legge tutti gli eventi dal file 'events.csv' e li restituisce come una lista di dizionari."""
    events = []
    csv_path = os.path.join('data', 'events.csv')
    try:
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                #Converti available_places a intero
                row['available_places'] = int(row['available_places'])
                events.append(row)
    except FileNotFoundError:
        print(f"Errore: File {csv_path} non trovato.")    
    
    return events

@app.route('/index')
def index():
    # ESERCIZIO 2
    '''Modificare la route /index per renderizzare un template index.html, che estende il
template di base. Il template deve visualizzare una tabella con gli eventi sportivi
disponibili. Se non ci sono eventi, mostrare il messaggio “Nessun evento disponibile”.'''
    events = load_events()
    return render_template('index.html', events=events)


# ESERCIZIO 3
@app.route('/event/<event_code>', methods=['GET'])
def event_detail(event_code):
    '''Mostra i dettagli di un singolo evento identificato dal suo codice'''
    events = load_events()
    event = next((e for e in events if e['code'] == event_code), None)
    return render_template('event.html', event=event), (404 if event is None else 200)

# ESERCIZIO 4
def save_events(events):
    '''Salva la lista di eventi nel file 'events.csv' '''
    csv_path = os.path.join('data', 'events.csv')
    headers = ['code', 'name', 'sport', 'date', 'place', 'available_places']
    try:
        with open(csv_path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            for event in events:
                writer.writerow(event)
    except IOError as e:
        print(f"ERRORE: Impossibile scrivere sul file {csv_path}. Dettagli: {e}")


@app.route('/api/book/<event_code>', methods = ['POST'])
def book_event(event_code):
    '''API per prenotare un posto per un evento'''
    # Per questo esercizio, assumiamo di prenotare 1 posto alla volta.
    places_required = 1
    events = load_events()
    event_to_look = next((e for e in events if e['code'] == event_code), None)

    # CASO 1: Evento non trovato
    if not event_to_look:
        return jsonify({'success': False, 'message': "Evento non trovato.", 'new_places': None}), 404
    
    # CASO 2: Posti non sufficienti
    if event_to_look['available_places'] < places_required:
        return jsonify({'success': False, 'message': f"Spiacenti, i posti per questo evento sono esauriti. Posti disponibili: {event_to_look['available_places']}", 'new_places': event_to_look['available_places']}), 400

    # CASO 3: Prenotazione riuscita
    event_to_look['available_places'] -= places_required
    save_events(events)

    return jsonify({
        'success': True,
        'message': "Prenotazione effettuata con successo!",
        'new_places': event_to_look['available_places']
    })



# ESERCIZIO 5
@app.route('/api/events/json', methods = ['GET'])
def events_json():
    '''API per leggere tutti gli eventi in formato JSON'''
    events = load_events()
    # Flask converte automaticamente le liste di dizionari in una risposta JSON
    return jsonify(events)

@app.route('/api/events/json/<event_code>', methods = ['GET'])
def event_detail_json(event_code):
    '''API per restituire i dettagli di un evento dato il suo codice'''
    events = load_events()
    event = next((e for e in events if e['code'] == event_code), None)
    if event is None:
        # Se l'evento non viene trovato, restituiamo un errore 404 in formato JSON
        return jsonify({'error': 'Impossibile trovare l\'evento'}), 404
    else:
        # Se l'evento viene trovato, lo restituiamo come JSON
        return jsonify(event)



# ESERCIZIO 6
@app.route('/react')
@app.route('/react/<path:path>')
def react_app(path=None):
    """Serve il file HTML di base per l'applicazione React."""
    return render_template('index_react.html')







if __name__ == '__main__':
    app.run(debug=True)
