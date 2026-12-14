# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################
# Function to teleport agent to me
def Teleport():
    agent.teleport_to_player()

player.on_chat("tp", Teleport)

def Forward(steps):
    agent.move(FORWARD, steps)

player.on_chat("fw", Forward)

def Backward(steps):
    agent.move(BACK, steps)

player.on_chat("bw", Backward)

def Left(steps):
    agent.move(LEFT, steps)

player.on_chat("ml", Left)

def Right(steps):
    agent.move(RIGHT, steps)

player.on_chat("mr", Right)

def Up(steps):
    agent.move(UP, steps)

player.on_chat("up", Up)

def Down(steps):
    agent.move(DOWN, steps)

player.on_chat("dw", Down)

def TurnLeft():
    agent.turn(TurnDirection.LEFT)

player.on_chat("tl", TurnLeft)

def TurnRight():
    agent.turn(TurnDirection.RIGHT)

player.on_chat("tr", TurnRight)

def ObstacleCourse():
    agent.move(FORWARD, 4)
    agent.move(LEFT, 4)
    agent.move(FORWARD, 3)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 3)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)

player.on_chat("ob", ObstacleCourse)


################## On Chat Commands Section #####################
