# Ecosistema de Microservicios Distribuidos con Docker

Proyecto académico desarrollado para la asignatura Sistemas Operativos.

## Autor

* Manuela Perez Garcia

---

# Descripción General

Este proyecto implementa una arquitectura híbrida de microservicios utilizando Docker, integrando servicios desplegados tanto en Google Cloud Platform (GCP) como en un entorno local basado en Docker Desktop y WSL2.

El sistema está compuesto por:

* Base de datos MySQL desplegada en la nube.
* Contenedor de backup y sincronización automática.
* Frontend web desarrollado con Flask.
* Nginx como proxy inverso.
* Redes Docker para comunicación interna.
* Docker Volumes para persistencia de datos.

---

# Tecnologías Utilizadas

* Docker
* Docker Compose
* Python
* Flask
* MySQL
* Nginx
* Google Cloud Platform
* WSL2
* Docker Networks
* Docker Volumes

---

# Arquitectura del Sistema

El sistema implementa una arquitectura distribuida basada en microservicios:

## Contenedor 1: Base de Datos MySQL (Cloud)

* Almacena los datos principales del sistema.
* Desplegado en una máquina virtual Ubuntu en GCP.
* Persistencia mediante Docker Volumes.
* Acceso administrado mediante Nginx.

## Contenedor 2: Backup Worker

* Realiza sincronización y backups automáticos.
* Implementado en Python.
* Genera copias periódicas utilizando ciclos temporizados.
* Los backups son persistentes mediante volúmenes Docker.

## Contenedor 3: Frontend Flask

* Interfaz web del sistema.
* Consulta APIs externas.
* Consulta la base de datos MySQL.
* Implementa concurrencia para operaciones I/O-bound.
* Ejecutado con límite de 2 vCPU y 2 GB RAM.

---

# Estructura del Proyecto

```text
ecosistema-microservicios-docker/
│
├── frontend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── backup-worker/
│   ├── backup.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── nginx/
│   └── nginx.conf
│
├── evidencias/
│
├── informe/
│   └── informe_microservicios.pdf
│
├── docker-compose.yml
├── README.md
└── .gitignore
```

---

# Despliegue del Proyecto

## 1. Clonar repositorio

```bash
git clone https://github.com/Manuela188/ecosistema-microservicios-docker.git
```

## 2. Entrar al proyecto

```bash
cd ecosistema-microservicios-docker
```

## 3. Construir contenedores

```bash
docker compose build
```

## 4. Levantar servicios

```bash
docker compose up -d
```

## 5. Verificar contenedores

```bash
docker ps
```

## 6. Verificar redes Docker

```bash
docker network ls
```

## 7. Abrir frontend

```text
http://localhost:5000
```

---

# Concurrencia Implementada

El frontend implementa concurrencia para consultas HTTP a APIs externas.

Se utilizó concurrencia debido a que las solicitudes corresponden a tareas I/O-bound, donde el sistema permanece esperando respuestas de red.

Beneficios obtenidos:

* Mejor tiempo de respuesta.
* Evita bloqueos.
* Mayor eficiencia.
* Mejor aprovechamiento del procesador.

---

# Persistencia de Datos

La persistencia fue implementada mediante Docker Volumes.

Se utilizaron volúmenes para:

* Base de datos MySQL.
* Backups automáticos.

Esto garantiza que la información permanezca disponible incluso después de reiniciar o eliminar contenedores.

---

# Docker Networks

Los contenedores se comunican mediante una red personalizada:

```bash
docker network create red_microservicios
```

Docker permite resolución automática de nombres mediante DNS interno, evitando el uso de direcciones IP manuales.

---

# Evidencias

La carpeta `/evidencias` contiene capturas de:

* docker ps
* frontend funcionando
* consultas MySQL
* API externa
* docker network ls
* docker stats

---

# Comandos Importantes

## Reiniciar servicios

```bash
docker compose restart
```

## Detener servicios

```bash
docker compose down
```

## Ver logs

```bash
docker logs frontend_container
```

---

# Resultados

El sistema logró:

* Comunicación entre contenedores.
* Persistencia correcta.
* Automatización de backups.
* Consumo de APIs externas.
* Funcionamiento bajo restricciones de recursos.
* Integración entre nube y entorno local.

---

# Autor

Manuela Perez Garcia

Universidad Autónoma de Manizales
Departamento de Ciencias Computacionales
