Server starten befehl reihenfolge:
# docker-compose up airflow-init
# docker-compose up
# docker ps (zum chekcen ob alles läuft)

Container beenden und wieder starten:

# docker compose down -v
# docker compose up -d

Mit Containern interagieren:

# docker exec ContainerID airflow version


Mit Airflow API interagieren:

# curl -X POST http://localhost:8080/auth/token \
  -H 'Content-Type: application/json' \
  -d '{"username":"airflow","password":"airflow"}' (Die Antwort gibt den Token für den nächsten Schritt)
# curl -i http://localhost:8080/api/v2/dags \
  -H 'Authorization: Bearer <access_token>' (Gibt alle DAGs aber nicht lesbar formatiert, daher nächster Comand als bessere Möglichkeit)

# curl -sS http://localhost:8080/api/v2/dags \
  -H 'Authorization: Bearer <NEUER_TOKEN>' | jq .


  TESTS:
  wenn CI lint test fehlschlägt muss erst noch
  # ruff format .
  im Terminal ausgeführt werden