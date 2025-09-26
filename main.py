import turtle

# Ekranımızı (Screen) oluşturuyoruz / Create our drawing screen
drawing_board = turtle.Screen()

# Ekranın arka plan rengini ayarlıyoruz (kırmızı) / Set background color of the screen (red)
drawing_board.bgcolor("red")

# Ekranın başlığını ayarlıyoruz / Set the title of the screen
drawing_board.title("PYTHON TURTLE")

# Turtle (kaplumbağa) nesnesi oluşturuyoruz / Create a turtle instance
turtle_instance = turtle.Turtle()

# 4 kez tekrarla (kare için) / Repeat 4 times (for a square)
for i in range(4):
    turtle_instance.forward(100)   # 100 birim ileri git / Move forward 100 units
    turtle_instance.left(90)       # 90 derece sola dön / Turn left 90 degrees


''' making square with out for loop
# Bir kaplumbağa (turtle) nesnesi oluşturuyoruz / Create a turtle instance
turtle_instance = turtle.Turtle()

# 100 birim ileri git / Move forward by 100 units
turtle_instance.forward(100)

# 90 derece sola dön / Turn left 90 degrees
turtle_instance.left(90)

# 100 birim ileri git / Move forward by 100 units
turtle_instance.forward(100)

# 90 derece sola dön / Turn left 90 degrees
turtle_instance.left(90)

# 100 birim ileri git / Move forward by 100 units
turtle_instance.forward(100)

# 90 derece sola dön / Turn left 90 degrees
turtle_instance.left(90)

# 100 birim ileri git / Move forward by 100 units
turtle_instance.forward(100)

# Çizim işlemini bitir / Finish the drawing
'''
turtle.done()