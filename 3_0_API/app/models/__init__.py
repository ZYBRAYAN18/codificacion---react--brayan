"""
ARCHIVO: __init__.py
PROPOSITO: Inicializa el paquete de modelos de la aplicacion. Importa todas las
           clases de modelos desde sus respectivos modulos y las expone como parte
           del paquete 'app.models'. Esto permite importar todos los modelos desde
           un solo punto de entrada (por ejemplo: from app.models import Usuario,
           Rol, etc.) sin necesidad de conocer la estructura interna del paquete.
"""

# Modelo Asignacion (asignacion.py): asignacion de insumos a empleados
from app.models.asignacion import Asignacion

# Modelo Categoria (categoria.py): categorias de insumos (telas, botones, hilos, etc.)
from app.models.categoria import Categoria

# Modelo Cliente (cliente.py): clientes que realizan pedidos a la empresa
from app.models.cliente import Cliente

# Modelo DetalleOrden (detalle_orden.py): productos y cantidades de cada orden
from app.models.detalle_orden import DetalleOrden

# Modelo EstadoUsuario (estado_usuario.py): estados de usuario (activo, inactivo, etc.)
from app.models.estado_usuario import EstadoUsuario

# Modelo FichaTecnica (ficha_tecnica.py): composicion de cada producto en insumos
from app.models.ficha_tecnica import FichaTecnica

# Modelo Insumo (insumo.py): insumos o materias primas utilizados en produccion
from app.models.insumo import Insumo

# Modelo JornadaLaboral (jornada_laboral.py): jornadas laborales de los empleados
from app.models.jornada_laboral import JornadaLaboral

# Modelo MetodoPago (metodo_pago.py): metodos de pago aceptados
from app.models.metodo_pago import MetodoPago

# Modelo OrdenProduccion (orden_produccion.py): ordenes de produccion de clientes
from app.models.orden_produccion import OrdenProduccion

# Modelo Pago (pago.py): pagos realizados a los empleados por sus jornadas
from app.models.pago import Pago

# Modelo Producto (producto.py): productos finales fabricados en la empresa
from app.models.producto import Producto

# Modelo Rol (rol.py): roles del sistema (admin, empleado, etc.)
from app.models.rol import Rol

# Modelo UnidadMedida (unidad_medida.py): unidades de medida (metros, kg, unidades, etc.)
from app.models.unidad_medida import UnidadMedida

# Modelo Usuario (usuario.py): usuarios del sistema con datos y credenciales
from app.models.usuario import Usuario

__all__ = [
    "Rol",
    "EstadoUsuario",
    "Usuario",
    "Categoria",
    "UnidadMedida",
    "Insumo",
    "Producto",
    "FichaTecnica",
    "Cliente",
    "OrdenProduccion",
    "DetalleOrden",
    "MetodoPago",
    "JornadaLaboral",
    "Pago",
    "Asignacion",
]
