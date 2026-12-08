CREATE DATABASE IF NOT EXISTS `db_nexus_clean`
  DEFAULT CHARACTER SET latin1
  COLLATE latin1_swedish_ci;
USE `db_nexus_clean`;

CREATE TABLE `customers` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `phone` varchar(30) NOT NULL,
  `total_orders` int(11) DEFAULT 0,
  `total_spent` int(11) DEFAULT 0,
  PRIMARY KEY (`id`),
  UNIQUE KEY `phone` (`phone`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

CREATE TABLE `orders` (
  `id` varchar(20) NOT NULL,
  `name` varchar(100) NOT NULL,
  `phone` varchar(30) NOT NULL,
  `service` varchar(150) NOT NULL,
  `material` varchar(50) NOT NULL,
  `status` varchar(50) DEFAULT 'Diproses',
  `order_date` varchar(30) NOT NULL,
  `price` int(11) NOT NULL,
  `notes` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

CREATE TABLE `pesanan_chat` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nama_pelanggan` varchar(100) NOT NULL,
  `no_wa` varchar(25) NOT NULL,
  `layanan` varchar(100) NOT NULL,
  `jumlah_pasang` int(11) DEFAULT 1,
  `metode_antar` varchar(50) NOT NULL,
  `alamat_catatan` text DEFAULT NULL,
  `status_pesanan` varchar(50) DEFAULT 'Menunggu Konfirmasi',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;
