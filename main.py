import csv
import os
from array import array
from flask import Flask, render_template, flash, request, session, Response, url_for, send_from_directory, current_app, send_file, redirect
import concurrent.futures

from werkzeug.utils import secure_filename
import ar_master
from datetime import datetime
app = Flask(__name__)
app.config.from_object(__name__)
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'
mm=ar_master.master_flask_code()

@app.route("/")
def homepage():
    return render_template('index.html')


@app.route("/admin_home")
def admin_home():
    return render_template('admin_home.html')

@app.route("/admin", methods = ['GET', 'POST'])
def admin():
    if request.method == 'POST':
        un = request.form['username']
        pa = request.form['password']
        usern = mm.select_direct_query("select * from admin_details where username='" + str(un) + "' and password='" + str(pa) + "'")
        if usern:
            session['username'] = usern
            return render_template('admin_home.html', flash_message=True,data="Login Success")
        else:
            return render_template('admin.html', flash_message=True,data="Login Failed")
    return render_template('admin.html')




@app.route("/admin_add_coffee_shop", methods = ['GET', 'POST'])
def admin_add_coffee_shop():
    if request.method == 'POST':
        shop_name = request.form['shop_name']
        owner = request.form['owner']
        contact = request.form['contact']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']
        password = request.form['password']
        maxin = mm.find_max_id("coffee_shop_details")
        qq = "insert into coffee_shop_details values('" + str(maxin) + "','" + str(shop_name) + "','" + str(owner) + "','" + str(contact) + "','" + str(email) + "','" + str(address) + "','" + str(username) + "','"+str(password)+"','0','0')"
        mm.insert_query(qq)
        return render_template('admin_add_coffee_shop.html', flash_message=True, data="Registration Successfully")
    return render_template('admin_add_coffee_shop.html')



@app.route("/coffee_shop", methods = ['GET', 'POST'])
def coffee_shop():
    if request.method == 'POST':
        un = request.form['username']
        pa = request.form['password']
        usern = mm.select_direct_query("select * from coffee_shop_details where username='" + str(un) + "' and password='" + str(pa) + "'")
        if usern:
            session['coffee_shop'] = un
            return render_template('coffee_shop_home.html', flash_message=True,data="Login Success")
        else:
            return render_template('coffee_shop.html', flash_message=True,data="Login Failed")
    return render_template('coffee_shop.html')




@app.route("/coffee_shop_home")
def coffee_shop_home():
    return render_template('coffee_shop_home.html')


@app.route("/coffee_add_product", methods = ['GET', 'POST'])
def coffee_add_product():
    coffee_shop=session['coffee_shop']
    if request.method == 'POST':
        product_name = request.form['product_name']
        category = request.form['category']
        price = request.form['price']
        quantity = request.form['quantity']
        description = request.form['description']

        file = request.files['file']
        filename = secure_filename(file.filename)
        file.save(os.path.join("static/upload/", filename))
        now = datetime.now()
        formatted_date = now.strftime("%Y-%m-%d")
        formatted_time = now.strftime("%H:%M:%S")



        maxin = mm.find_max_id("product_details")
        qq = "insert into product_details values('" + str(maxin) + "','" + str(coffee_shop) + "','" + str(product_name) + "','" + str(category) + "','" + str(price) + "','" + str(quantity) + "','" + str(description) + "','"+str(filename)+"','0','0','0')"
        mm.insert_query(qq)
        return render_template('coffee_add_product.html', flash_message=True, data="Uploaddata Successfully")

    return render_template('coffee_add_product.html')


@app.route("/user", methods = ['GET', 'POST'])
def user():
    if request.method == 'POST':
        un = request.form['username']
        pa = request.form['password']
        usern = mm.select_direct_query("select * from user_details where username='" + str(un) + "' and password='" + str(pa) + "'")
        if usern:
            session['user'] = un
            return render_template('user_home.html', flash_message=True,data="Login Success")
        else:
            return render_template('user.html', flash_message=True,data="Login Failed")
    return render_template('user.html')




@app.route("/user_register", methods = ['GET', 'POST'])
def user_register():
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        email = request.form['email']
        address = request.form['address']
        username = request.form['username']

        password = request.form['password']
        maxin = mm.find_max_id("user_details")
        qq = "insert into user_details values('" + str(maxin) + "','" + str(name) + "','" + str(contact) + "','" + str(email) + "','" + str(address) + "','" + str(username) + "','"+str(password)+"','0','0')"
        mm.insert_query(qq)
        return render_template('user.html', flash_message=True, data="Registration Successfully")
    return render_template('user_register.html')



@app.route("/user_home")
def user_home():
    return render_template('user_home.html')




@app.route("/user_search_product", methods = ['GET', 'POST'])
def user_search_product():
    # qry="select * from product_details order by rating DESC,price ASC"
    first_list=[]
    second_list=[]
    qry="select * from product_details order by price"
    if request.method == 'POST':
        data = request.form['data']
        qry = "select * from product_details where product_name='"+str(data)+"'"
    data=mm.select_direct_query(qry)
    for x in data:
        rating=float(x[9])
        if rating>=2.5:
            first_list.append(x)
        else:
            second_list.append(x)
    #
    # print(first_list)
    # print(second_list)
    items=[]
    for y in first_list:
        items.append(y)

    for y in second_list:
        items.append(y)


    return render_template('user_search_product.html',items=items)



@app.route("/user_search_product_1/<string:id>", methods=['GET','POST'])
def user_search_product_1(id):
    user=session['user']
    session['id']=id
    data=mm.select_direct_query("select * from product_details where id='"+str(id)+"'")
    return render_template('user_search_product_1.html',items=data)



@app.route("/user_search_product_2", methods = ['GET', 'POST'])
def user_search_product_2():
    if request.method == 'POST':
        id=session['id']
        user=session['user']
        quantity = request.form['quantity']
        total = request.form['total']
        data = mm.select_direct_query("select * from product_details where id='" + str(id) + "'")

        maxin = mm.find_max_id("sales_details")
        qq = "insert into sales_details values('" + str(maxin) + "','" + str(user) + "','" + str(data[0][1]) + "','" + str(
            data[0][2]) + "','" + str(data[0][3]) + "','" + str(data[0][4]) + "','" + str(data[0][7]) + "','" + str(quantity) + "','" + str(total) + "','0','"+str(id)+"','0')"
        print(qq)
        mm.insert_query(qq)
    return render_template('user_home.html',msg="Thanks for Booking")





@app.route("/user_booking", methods = ['GET', 'POST'])
def user_booking():
    user = session['user']
    qry="select * from sales_details where user='"+str(user)+"' "
    data=mm.select_direct_query(qry)
    return render_template('user_booking.html',items=data)




@app.route("/user_rating", methods = ['GET', 'POST'])
def user_rating():
    user = session['user']
    qry="select * from sales_details where user='"+str(user)+"' and status='0'"
    data=mm.select_direct_query(qry)
    return render_template('user_rating.html',items=data)


@app.route("/user_rating_1/<string:id>/<string:pid>", methods=['GET','POST'])
def user_rating_1(id,pid):
    # print(id,pid)
    session['id']=id
    session['pid']=pid
    # data=mm.select_direct_query("select report from sales_details where id='"+str(id)+"'")
    # print(data)
    # pid=data[0][0]
    # qry="update sales_details set status='1' where id='"+str(id)+"'"
    # mm.insert_query(qry)
    data=mm.select_direct_query("select rating_1,count from product_details where id='"+str(pid)+"'")
    session['rating'] = data[0][0]
    session['count'] = data[0][1]

    return render_template('user_rating_1.html')




@app.route("/user_rating_2", methods = ['GET', 'POST'])
def user_rating_2():
    if request.method == 'POST':
        id=session['id']
        pid=session['pid']
        rating=session['rating']
        count=session['count']


        rating1 = request.form['rating']
        print(rating)
        qry="update sales_details set status='1',rating='"+str(rating1)+"' where id='"+str(id)+"'"
        mm.insert_query(qry)

        old_rating=float(rating)
        new_rating=float(rating1)
        count=float(count)
        count=count+1
        total_rate=old_rating+new_rating
        update_rating=(total_rate)/count
        update_rating = "{:.2f}".format(update_rating)
        qry1 = "update product_details set count='"+str(count)+"',rating='" + str(update_rating) + "',rating_1='"+str(total_rate)+"' where id='" + str(pid) + "'"
        mm.insert_query(qry1)
        return render_template('user_home.html', msg="Success")


@app.route("/coffee_booking", methods = ['GET', 'POST'])
def coffee_booking():
    coffee_shop = session['coffee_shop']
    qry="select * from sales_details where coffee_shop='"+str(coffee_shop)+"'"
    data=mm.select_direct_query(qry)
    return render_template('coffee_booking.html',items=data)


@app.route("/coffee_rating", methods = ['GET', 'POST'])
def coffee_rating():
    coffee_shop = session['coffee_shop']
    qry="select * from product_details where coffee_shop='"+str(coffee_shop)+"'"
    data=mm.select_direct_query(qry)
    return render_template('coffee_rating.html',items=data)



@app.route("/admin_rating", methods = ['GET', 'POST'])
def admin_rating():
    qry="select * from product_details"
    data=mm.select_direct_query(qry)
    return render_template('admin_rating.html',items=data)



@app.route("/admin_customer", methods = ['GET', 'POST'])
def admin_customer():
    qry="select * from user_details"
    data=mm.select_direct_query(qry)
    return render_template('admin_customer.html',items=data)


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True,host="0.0.0.0")