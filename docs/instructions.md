


## Configurations used for Legacy DB on EC2
 1. EC2 Instance type - t3a micro with Ubuntu Linux OS
 2. Storage volume attached -> 10GB size
 3. No static public IP added
 4. Installed Docker, Docker Compose v2 
 5. Security Group attached with port 22 ssh and port 1433 TCP for DB expose with only my system's IP



## Ingesting Data into AWS EC2 ( to simulate legacy system with only DB access, no api's )

 1. Download the data set from the source ( data/source/data.txt )
 2. Create EC2 instance > docker container MS SQL server > docker hub ref for img ( mcr.microsoft.com/mssql/server:2022-latest )
 3. SSH into the container, install docker, wirte a compose file with attached vol and run docker compose 
 4. Test connection to port 1433 which is the default port for mssql using the cmd -> nc -vz -w 5 <EC2_PUBLIC_IP> 1433
 5. Install the dependencies in req.txt file using pip install -r req.txt. Make sure to using Python 3.12.16 which is the version that I am using ( All packs are pinned w.r.t this version ).
 6. Run the cmd -> python ./scripts/ingest_legacy_data.py





