void setup() {
  Serial.begin(9600);
}

void loop() {
  int sensorValue = analogRead(A0);
  float voltage = sensorValue * (5.0 / 1023.0);
  float temperatureC = (voltage - 0.5) * 100.0;

  Serial.print("{\"temperature\":");
  Serial.print(temperatureC);
  Serial.print(",\"timestamp\":");
  Serial.print(millis());
  Serial.println("}");

  delay(1000);
}
