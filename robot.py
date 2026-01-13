import wpilib
import DriveTrain

class MyRobot(wpilib.TimedRobot):
    def robotInit(self):
        self.drivetrain = DriveTrain()
        self.joystick = wpilib.Joystick(0)
        
    def teleopPeriodic(self):
        velocidade = -self.joystick.getY()
        rotacao = self.joystick.getX()
        
        self.drivetrain.drive.arcadeDrive(velocidade, rotacao)
        
    # MODO PRECISAO
        if self.joystick.getRawButton(1):
            self.drivetrain.modo_precisao = True
        else:
            self.drivetrain.modo_precisao = False