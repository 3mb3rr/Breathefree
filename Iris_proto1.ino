#include <SoftwareSerial.h>
SoftwareSerial bt(10, 11); // RX, TX


int chestfsrpin = A2;
int bellyfsrpin = A1;

float period = 0;
int chestvalue = 0;
int bellyvalue = 0;

void setup() 
{
  pinMode(chestfsrpin , INPUT);

pinMode(bellyfsrpin , INPUT);
bt.begin(9600);
Serial.begin(9600);
//9600 is the number of bits transmitted per second 

  bt.print("chest");
  bt.print(",");
  bt.println("belly");

}

void loop() 
{
  chestvalue = analogRead(chestfsrpin);
  bellyvalue = analogRead(bellyfsrpin);
  period = millis(); // counter which is used for accuring time

//   Serial.print(chestvalue);
//   Serial.print(",");
  chestvalue = map(chestvalue, 300, 900 , 0, 1023); 

   Serial.print(period);
   Serial.print(",");
   Serial.print(chestvalue);
   Serial.print(",");
   Serial.println(bellyvalue);
  
   bt.print(period);
   bt.print(",");
   bt.print(chestvalue);
   bt.print(",");
   bt.println(bellyvalue);
  
}
