from flask import Blueprint, render_template, request, redirect, url_for, flash
from src.models.model_links import Link
from src.models.model_links_mongo import LinkMongo


links_c = Blueprint('links_c', __name__, template_folder='../templates')


# ─────────────────────────────────────────────────────────────
#  Inicio
# ─────────────────────────────────────────────────────────────

@links_c.route('/')
def index():
    return redirect(url_for('links_c.home'))


# ─────────────────────────────────────────────────────────────
#  HOME – Formulario para acortar enlace
# ─────────────────────────────────────────────────────────────

@links_c.route('/home', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        original_url = request.form.get('original_url', '').strip()
        image_url    = request.form.get('image_url', '').strip()
        description  = request.form.get('description', '').strip()

        if not original_url or not image_url or not description:
            flash('Todos los campos son obligatorios.', 'danger')
            return render_template('home.html', active='home')

        if not original_url.startswith(('http://', 'https://')):
            original_url = 'https://' + original_url

        if not image_url.startswith(('http://', 'https://', 'data:image')):
            flash('La dirección de imagen no es válida.', 'danger')
            return render_template('home.html', active='home')

        if Link.existe_url(original_url):
            flash('Este enlace ya fue acortado anteriormente.', 'warning')
            return render_template('home.html', active='home')

        short_code = Link.generar_codigo_unico()
        link_id    = Link.crear_link(original_url, short_code, description)
        LinkMongo.crear_link(link_id, short_code, image_url)

        flash('¡Enlace acortado exitosamente!', 'success')
        return redirect(url_for('links_c.enlaces'))

    return render_template('home.html', active='home')


# ─────────────────────────────────────────────────────────────
#  ENLACES – Lista de todos los enlaces
# ─────────────────────────────────────────────────────────────

@links_c.route('/enlaces')
def enlaces():
    links = Link.leer_links()
    for link in links:
        doc = LinkMongo.obtener_link(link['short_code'])
        link['image_url'] = doc.get('image_url', '') if doc else ''
        link['clicks']    = doc.get('clicks', 0)    if doc else 0
    return render_template('enlaces.html', links=links, active='enlaces')


# ─────────────────────────────────────────────────────────────
#  REDIRECCIÓN – Usar enlace acortado
# ─────────────────────────────────────────────────────────────

@links_c.route('/r/<short_code>')
def redirect_link(short_code):
    link = Link.obtener_por_codigo(short_code)
    if link:
        LinkMongo.incrementar_clicks(short_code)
        return redirect(link['original_url'])
    flash('Enlace no encontrado.', 'warning')
    return redirect(url_for('links_c.home'))


# ─────────────────────────────────────────────────────────────
#  ELIMINAR enlace
# ─────────────────────────────────────────────────────────────

@links_c.route('/eliminar/<int:link_id>', methods=['POST'])
def eliminar_link(link_id):
    link = Link.obtener_por_id(link_id)
    if link:
        LinkMongo.eliminar_link(link['short_code'])
        Link.eliminar_link(link_id)
        flash('Enlace eliminado correctamente.', 'success')
    else:
        flash('Enlace no encontrado.', 'warning')
    return redirect(url_for('links_c.enlaces'))
