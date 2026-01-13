import wpilib
from wpilib.drive import DifferentialDrive
import rev
class DriveTrain:
    def __init__(self):
        self.LeftFront_motor = rev.SparkMax("id", rev.SparkLowLevel.MotorType.kBrushless)
        self.LeftBack_motor = rev.SparkMax("id", rev.SparkLowLevel.MotorType.kBrushless)
        self.RightFront_motor = rev.SparkMax("id", rev.SparkLowLevel.MotorType.kBrushless)
        self.RightBack_motor = rev.SparkMax("id", rev.SparkLowLevel.MotorType.kBrushless)
        
        self.left_motors = (self.LeftFront_motor, self.LeftBack_motor)
        self.right_motors = (self.RightFront_motor, self.RightBack_motor)

        self.drive = DifferentialDrive(self.left_motors, self.right_motors)
    
        self.modo_precisao = False
        
    # MOVIMENTAÇAO FRENTE/TRAS
    def andar_pra_frente(self, ativado: bool):
        if ativado:
            velocidade = 0.5 if self.modo_precisao else 0.8
            self.drive.tankDrive(velocidade, velocidade)
        else:
            self.drive.stopMotor()
            
    def andar_pra_tras(self, ativado: bool):
        if ativado:
            velocidade = -0.5 if self.modo_precisao else -0.8
            self.drive.tankDrive(velocidade, velocidade)
        else:
            self.drive.stopMotor()
            
    def andar_pra_frente_metros(self, metros: float):
        self.drive.tankDrive(0.5, 0.5)
        
    def andar_pra_tras_metros(self, metros: float):
        self.drive.tankDrive(-0.5, -0.5)
        
    # MOVIMENTAÇAO DIREITA/ESQUERDA
    def virar_90_positiv0(self, ativo: bool):
        if ativo:
            self.drive.tankDrive(0.5, -0.5)
        else:
            self.drive.stopMotor()
    
    def virar_90_negatrivo(self, ativo: bool):
        if ativo:
            self.drive.tankDrive(-0.5, 0.5)
        else:
            self.drive.stopMotor()
            
    def virar_180(self, ativo: bool):
        if ativo:
            self.drive.tankDrive(0.5, -0.5)
        else:
            self.drive.stopMotor()
            
    def virar_x_graus(self, graus: float):
        velocidade = 0.5 if graus > 0 else -0.5
        self.drive.tankDrive(velocidade, -velocidade)
        
    def virar_esquerda(self, intensidade: float):
        self.drive.tankDrive(intensidade, -intensidade)
        
    def virar_direita(self, intensidade: float):
        self.drive.tankDrive(-intensidade, intensidade)
        
    #EXTRAS
    def arcadeDrive(self, rotacao: float, velocidade: float):
        self.drive.arcadeDrive(velocidade, rotacao)
        
    def set_modo_precisao(self, ativado: bool):
        self.modo_precisao = ativado