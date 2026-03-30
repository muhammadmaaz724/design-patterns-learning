from abc import ABC, abstractmethod

class fly_behavior(ABC):
      @abstractmethod
      def fly(self):
            pass
            
class quack_behavior(ABC):
      @abstractmethod
      def quack(self):
            pass
      
class fly_with_wings(fly_behavior):
      def fly(self):
            print("I am flying with wings")
            
class fly_no_way(fly_behavior):
      def fly(self):
            print("I can't fly")
            
class quack(quack_behavior):
      def quack(self):
            print("Quack")
            
class mute_quack(quack_behavior):
      def quack(self):
            print("<< Silence >>")

class duck():
      def __init__(self, fly_behavior, quack_behavior):
            self.fly_behavior = fly_behavior
            self.quack_behavior = quack_behavior

      def fly(self):
            self.fly_behavior.fly()
      
      def quack(self):
            self.quack_behavior.quack()

      def set_fly_behavior(self, fly_behavior):
            self.fly_behavior = fly_behavior
            
      def set_quack_behavior(self, quack_behavior):
            self.quack_behavior = quack_behavior
      
      def display(self):
            print("I am a duck")
            
class mallard_duck(duck):
      def __init__(self):
            super().__init__(fly_with_wings(), quack())     
            
class rubber_duck(duck):
      def __init__(self):
            super().__init__(fly_no_way(), mute_quack())
            
if __name__ == "__main__":

      mallard = mallard_duck()
      rubber = rubber_duck()
      
      mallard.display()
      mallard.fly()
      mallard.quack()
      
      rubber.display()
      rubber.fly()
      rubber.quack()