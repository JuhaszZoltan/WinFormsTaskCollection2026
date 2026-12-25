-- Állatmenhely: a 9.4 feladat adatbázisa (MySQL vagy MariaDB)
-- Újrafuttatható: a táblákat eldobja, és az eredeti adatokkal hozza létre újra.
SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS shelter
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_hungarian_ci;
USE shelter;

DROP TABLE IF EXISTS treatments;
DROP TABLE IF EXISTS animals;

CREATE TABLE animals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    species VARCHAR(30) NOT NULL,
    birth_year INT NULL,
    arrived_on DATE NOT NULL,
    photo VARCHAR(100) NULL,
    adopted_on DATE NULL
);

CREATE TABLE treatments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    animal_id INT NOT NULL,
    treated_on DATE NOT NULL,
    description VARCHAR(100) NOT NULL,
    cost INT NOT NULL,
    FOREIGN KEY (animal_id) REFERENCES animals(id)
);

INSERT INTO animals (id, name, species, birth_year, arrived_on, photo, adopted_on) VALUES
    (1, 'Bodri', 'kutya', 2019, '2026-02-11', 'bodri.png', NULL),
    (2, 'Cirmos', 'macska', 2022, '2026-03-02', 'cirmos.png', NULL),
    (3, 'Morzsi', 'kutya', NULL, '2026-03-19', NULL, NULL),
    (4, 'Mázli', 'macska', 2025, '2026-04-07', 'mazli.png', '2026-05-23'),
    (5, 'Árnyék', 'macska', 2020, '2026-04-28', 'arnyek.png', NULL),
    (6, 'Tapsi', 'nyúl', 2024, '2026-05-05', 'tapsi.png', NULL),
    (7, 'Zsömle', 'kutya', 2023, '2026-05-30', 'zsomle.png', '2026-08-14'),
    (8, 'Bodri', 'kutya', 2024, '2026-06-16', NULL, NULL),
    (9, 'Mici', 'macska', NULL, '2026-06-21', 'mici.png', NULL),
    (10, 'Ödön', 'teknős', 1998, '2026-07-09', NULL, NULL),
    (11, 'Füles', 'nyúl', 2025, '2026-07-31', NULL, '2026-09-06'),
    (12, 'Szellő', 'kutya', 2021, '2026-08-18', 'szello.png', NULL),
    (13, 'Pamacs', 'macska', 2026, '2026-09-12', NULL, NULL),
    (14, 'Lusta', 'macska', 2016, '2026-10-03', NULL, NULL),
    (15, 'Csibész', 'kutya', 2025, '2026-11-08', NULL, NULL),
    (16, 'Zokni', 'macska', 2024, '2026-12-01', NULL, NULL);

INSERT INTO treatments (id, animal_id, treated_on, description, cost) VALUES
    (1, 1, '2026-02-12', 'általános vizsgálat', 6500),
    (2, 1, '2026-02-12', 'veszettség elleni oltás', 7000),
    (3, 1, '2026-09-21', 'fogkő eltávolítása', 24000),
    (4, 2, '2026-03-03', 'általános vizsgálat', 6500),
    (5, 2, '2026-03-20', 'ivartalanítás', 22000),
    (6, 3, '2026-03-19', 'sebkezelés', 11500),
    (7, 3, '2026-03-26', 'varratszedés', 4000),
    (8, 3, '2026-04-02', 'mikrochip beültetése', 5500),
    (9, 3, '2026-04-02', 'veszettség elleni oltás', 7000),
    (10, 4, '2026-04-08', 'általános vizsgálat', 6500),
    (11, 5, '2026-04-29', 'általános vizsgálat', 6500),
    (12, 5, '2026-05-12', 'ivartalanítás', 22000),
    (13, 5, '2026-11-17', 'vérvétel', 9800),
    (14, 6, '2026-05-06', 'karomvágás', 2500),
    (15, 7, '2026-05-30', 'általános vizsgálat', 6500),
    (16, 7, '2026-06-01', 'mikrochip beültetése', 5500),
    (17, 8, '2026-06-17', 'általános vizsgálat', 6500),
    (18, 8, '2026-06-17', 'féreghajtás', 3200),
    (19, 9, '2026-06-22', 'szemcsepp felírása', 3900),
    (20, 10, '2026-07-10', 'általános vizsgálat', 8500),
    (21, 12, '2026-08-19', 'mikrochip beültetése', 5500),
    (22, 12, '2026-08-19', 'veszettség elleni oltás', 7000),
    (23, 12, '2026-10-05', 'allergiateszt', 18500),
    (24, 14, '2026-10-04', 'vérvétel', 9800),
    (25, 14, '2026-10-11', 'diétás táp', 7600),
    (26, 15, '2026-11-09', 'általános vizsgálat', 6500);
