CREATE DATABASE IF NOT EXISTS blogdb;

CREATE TABLE IF NOT EXISTS blogdb.users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50),
  password VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS blogdb.posts (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255),
  content TEXT,
  author VARCHAR(50),
  date DATETIME
);

INSERT INTO blogdb.users (username, password) VALUES ('admin', 'P@ssw0rd!');
INSERT INTO blogdb.posts (title, content, author, date)
VALUES 
  (
    'Monas',
    'Monas, atau Monumen Nasional, merupakan simbol perlawanan dan semangat rakyat Indonesia dalam merebut kemerdekaan dari penjajah. Terletak di jantung kota Jakarta, Monas memiliki tinggi 132 meter dan ditutup oleh lidah api berlapis emas seberat 50 kilogram di puncaknya. Di dalamnya terdapat museum sejarah perjuangan nasional serta lift yang membawa pengunjung ke puncak untuk menikmati panorama kota Jakarta. Monas tak hanya menjadi ikon wisata, tetapi juga tempat edukatif dan tempat upacara kenegaraan yang penting.',
    'admin',
    NOW()
  ),
  (
    'Ragunan',
    'Kebun Binatang Ragunan adalah kebun binatang seluas lebih dari 140 hektar yang terletak di Jakarta Selatan. Didirikan pada tahun 1864, Ragunan merupakan salah satu kebun binatang tertua di Asia. Dengan koleksi lebih dari 2000 satwa dari berbagai spesies, pengunjung dapat melihat hewan langka seperti orangutan, komodo, harimau sumatra, dan burung cendrawasih. Area yang rindang, fasilitas edukatif, serta harga tiket yang terjangkau menjadikan Ragunan sebagai destinasi favorit keluarga pada akhir pekan maupun libur nasional.',
    'admin',
    NOW()
  ),
  (
    'Kepulauan Seribu',
    'Kepulauan Seribu, meskipun secara administratif bagian dari DKI Jakarta, menawarkan suasana tropis yang kontras dengan hiruk-pikuk ibu kota. Terdiri dari lebih dari 100 pulau kecil, kawasan ini menjadi destinasi populer untuk liburan singkat, menyelam, snorkeling, dan wisata bahari. Pulau-pulau seperti Tidung, Pramuka, dan Macan menawarkan pengalaman berbeda mulai dari wisata edukasi laut hingga resort mewah. Air laut yang jernih, pasir putih, dan aktivitas outdoor menjadikan Kepulauan Seribu surga tersembunyi yang mudah dijangkau dari Jakarta.',
    'admin',
    NOW()
  );