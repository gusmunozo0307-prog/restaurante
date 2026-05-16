USE restaurante_db;

CREATE TABLE IF NOT EXISTS menu(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    descripcion TEXT,
    precio DECIMAL(10,2),
    imagen VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS pedidos(
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente VARCHAR(100),
    producto VARCHAR(100),
    cantidad INT,
    mesa INT,
    estado VARCHAR(50) DEFAULT 'Pendiente',
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO menu(nombre,descripcion,precio,imagen)
VALUES
('Tomahawk Steak','Corte premium gourmet',120000,'steak.jpg'),
('Langosta Deluxe','Langosta con mantequilla fina',150000,'langosta.jpg'),
('Risotto Trufado','Risotto italiano premium',80000,'risotto.jpg'),
('Sushi Imperial','Selección premium japonesa',95000,'sushi.jpg'),
('Pasta Carbonara Deluxe','Pasta cremosa italiana',65000,'pasta.jpg'),
('Cheesecake Luxury','Postre premium gourmet',28000,'cheesecake.jpg');
