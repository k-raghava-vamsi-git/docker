FROM postgres:14.2  

ENV POSTGRES_PASSWORD=welcome123
ENV POSTGRES_DB=my_pgs_db

COPY init.sql /docker-entrypoint-initdb.d/

EXPOSE 5432