-- SQLite

-- Tabel Mahasiswa
CREATE TABLE mahasiswa (
    nim     VARCHAR(10) NOT NULL,
    nama    VARCHAR(20) NOT NULL,
    alamat  VARCHAR(30) NOT NULL,
    PRIMARY KEY (nim)
);

-- Tabel Mata Kuliah
CREATE TABLE matkul (
    kode_matkul VARCHAR(10) NOT NULL,
    nama_matkul VARCHAR(50) NOT NULL,
    sks         INTEGER NOT NULL,
    PRIMARY KEY (kode_matkul)
);
