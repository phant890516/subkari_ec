from flask import render_template, Blueprint

from ..db import connect_db

brand_serach_bp = Blueprint('brand_serach', __name__, url_prefix='/brand')


# TRAVASTOKYOのページ
@brand_serach_bp.route('/TRAVASTOKYO')
def TRAVASTOKYO():

    # DB接続
    con = connect_db()
    cur = con.cursor(dictionary=True)

    cur.execute("""
                
        SELECT p.id AS product_id, p.name AS product_name, p.rentalPrice, p.`for`,
                
        (
        SELECT i.img
        FROM m_productImg AS i
        WHERE i.product_id = p.id
        ORDER BY i.img ASC
        LIMIT 1
        ) AS img
                
        FROM m_product AS p
        WHERE p.brand_id = 1;
                
    """)

    rows = cur.fetchall()

    cur.close()
    con.close()


    return render_template('brand/TRAVASTOKYO.html', rows=rows)

