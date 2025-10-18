import turtle

# Membuat objek turtle
t = turtle.Turtle()
t.screen.bgcolor("black")
t.pensize(2)
t.color("green")
t.left(90)
t.backward(60)
t.speed(0)  # 0 adalah kecepatan maksimum
t.shape("turtle")

# Fungsi rekursif untuk menggambar bentuk seperti pohon cinta
def love(branch_length):
    if branch_length < 10:
        return
    else:
        t.forward(branch_length)
        t.color("pink")
        t.circle(2)
        t.color("green")
        t.left(30)

        love(branch_length * 0.75)

        t.right(60)

        love(branch_length * 0.75)

        t.left(30)
        t.backward(branch_length)

# Memanggil fungsi utama
love(60)
turtle.done()