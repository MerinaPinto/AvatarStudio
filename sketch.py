from p5 import *

def setup():
  global x
  createCanvas(500,500)
  x = 150
  global spin
  spin = 0 

  global headColor 
  headColor = createColorPicker("magenta")
  headColor.position(30,110)

  global bodyColor
  bodyColor = createColorPicker("lightgreen")
  bodyColor.position(30,150)

  global propellerspeed, propeller
  propellerspeed = 0
  propeller = createSlider(1, 10, 5, 1)
  propeller.position(30,70)


def draw():
  global x
  global y
  global spin


  landscape()
  alienhead()
  alienbody()
  alieneye()
  aliensmile()
  transparentbox()
  sliderpropeler()
  

def landscape():
  global y
  global x
  
  y= random(350,450)
  background("skyblue")
  #circle
  fill("yellow")
  noStroke()
  circle(0,500,200)
  #rectangle/ground
  #rect(x,y,w,h)
  fill("green")
  stroke("lightgreen")
  strokeWeight(4)
  rect(0,0,500,35)
  #cloud/oval
  #ellipse(x,y,w,h)
  fill("white")
  noStroke()
  ellipse(x,y,100,50)
  x=x+1

  
def alienhead():
  global headColor
  #ellipse/ alien head
  hc = headColor.value() 

  fill(hc)
  
  noStroke()
  ellipse(250, 300, 50,100)


def alienbody():
  global bodyColor
  #ellipse/ alien body

  bc = bodyColor.value()
  fill(bc)
 
  noStroke()
  ellipse(250, 175, 75,150)

  

def alieneye():
  #ellipse/ alien eye
  eyeX = 250
  eyeY = 310
  eyeLength = 45
  eyeWidth = 20
  fill("white")
  noStroke()
  ellipse(eyeX, eyeY, eyeLength,eyeWidth) 

  xRatio = (mouseX-eyeX)/eyeX
  yRatio = (mouseY-eyeY)/eyeY

  pupilX = eyeX + xRatio * eyeLength/2
  pupilY = eyeY + yRatio * eyeWidth/2
  
  #ellipse/ alien pupil
  fill("blue")
  noStroke()
  circle(pupilX, pupilY, 15) #circle(x,y,diameter)
  #circle(eyeX, eyeY, 15) #circle(x,y,diameter)


def aliensmile():
  #line/ alien smile
   #arc(x,y,w,h,startangle,stopangle)
  stroke("black")
  noFill()
  strokeWeight(3)
  arc(250,285,25,25,180,360)

def transparentbox(): 
  #transparent box
  fill(0, 50)
  rect(10,20,170,200)

  
  fill("black")
  strokeWeight(0.5)
  text("Body",100,135)

 
  fill("black")
  strokeWeight(0.5)
  text("Head",100,90)


  
def sliderpropeler():
  global spin
  propellerspeed = propeller.value()
  push()
  translate(250,75)
  spin = spin + propellerspeed
  rotate(spin)
  fill("orange")
  noStroke()
  ellipse(0,0, 75,50)
  pop()



 #if propeller.value() > 5:
    #spin = spin + 20
  #else: 
    #spin = spin + 5
    
