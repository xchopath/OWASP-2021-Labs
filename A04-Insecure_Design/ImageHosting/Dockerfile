FROM php:8.1-apache

RUN docker-php-ext-install mysqli

# Aktifkan mod_rewrite & allow uploads
RUN a2enmod rewrite

# Copy kode ke dalam container
COPY src/ /var/www/html/
COPY uploads/ /var/www/html/uploads/
RUN chmod -R 777 /var/www/html/uploads/

