from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL
from flask_socketio import SocketIO
import config

app = Flask(__name__)

# MYSQL

app.config['MYSQL_HOST'] = config.MYSQL_HOST
app.config['MYSQL_USER'] = config.MYSQL_USER
app.config['MYSQL_PASSWORD'] = config.MYSQL_PASSWORD
app.config['MYSQL_DB'] = config.MYSQL_DB

mysql = MySQL(app)

socketio = SocketIO(app)

# INICIO

@app.route('/')
def index():

    cursor = mysql.connection.cursor()

    cursor.execute("""
    SELECT * FROM menu
    ORDER BY categoria
    """)

    productos = cursor.fetchall()

    return render_template(
        'index.html',
        productos=productos
    )


# GUARDAR PEDIDO

@app.route('/pedido', methods=['POST'])
def pedido():

    cliente = request.form['cliente']
    producto = request.form['producto']
    cantidad = request.form['cantidad']
    mesa = request.form['mesa']

    cursor = mysql.connection.cursor()

    cursor.execute("""
    INSERT INTO pedidos(
        cliente,
        producto,
        cantidad,
        mesa
    )
    VALUES(%s,%s,%s,%s)
    """, (
        cliente,
        producto,
        cantidad,
        mesa
    ))

    mysql.connection.commit()

    socketio.emit(
        'nuevo_pedido',
        {
            'mensaje': 'Nuevo pedido'
        }
    )

    return redirect('/')


# PANEL COCINA

@app.route('/cocina')
def cocina():

    cursor = mysql.connection.cursor()

    cursor.execute("""
    SELECT * FROM pedidos
    ORDER BY mesa ASC
    """)

    pedidos = cursor.fetchall()

    return render_template(
        'cocina.html',
        pedidos=pedidos
    )


# PEDIDO LISTO

@app.route('/estado/<int:id>')
def estado(id):

    cursor = mysql.connection.cursor()

    cursor.execute("""
    UPDATE pedidos
    SET estado='Listo'
    WHERE id=%s
    """, [id])

    mysql.connection.commit()

    return redirect('/cocina')


# FALTA PRODUCTO

@app.route('/faltante/<int:id>')
def faltante(id):

    cursor = mysql.connection.cursor()

    cursor.execute("""
    UPDATE pedidos
    SET estado='Falta Producto'
    WHERE id=%s
    """, [id])

    mysql.connection.commit()

    return redirect('/cocina')


if __name__ == '__main__':

    socketio.run(
        app,
        debug=True
    )