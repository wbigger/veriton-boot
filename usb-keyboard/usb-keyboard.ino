#include <USB.h>
#include <USBHIDKeyboard.h>

USBHIDKeyboard keyboard;

const int BOOT_BUTTON = 0;  // GPIO0 è il pulsante BOOT
bool lastButtonState = HIGH;
unsigned long lastDebounceTime = 0;
const unsigned long debounceDelay = 50;

const char* textToSend = "insmod lvm\n"
                         "set root=(hd1,gpt2)\n"
                         "linux /vmlinuz root=/dev/mapper/ubuntu--vg-ubuntu--lv ro\n"
                         "initrd /initrd.img\n"
                         "boot\n";

void sendCommand() {
  Serial.println("Invio comando...");

  // Vai alla grub shell con c
  keyboard.print("c\n");

  // Uso di e+ctrl-c
  // keyboard.print("c\n");
  // Invia Ctrl+C
  // keyboard.press(KEY_LEFT_CTRL);
  // keyboard.press('c');
  // keyboard.releaseAll();
  delay(200);
  
  // Invia il testo
  // keyboard.print(textToSend);
  keyboard.print("insmod lvm\n");
  delay(200);
  keyboard.print("set root=(hd1,gpt2)\n");
  delay(200);
  keyboard.print("linux /vmlinuz root=/dev/mapper/ubuntu--vg-ubuntu--lv ro\n");
  delay(2000);
  keyboard.print("initrd /initrd.img\n");
  delay(200);
  keyboard.print("boot\n");

  Serial.println("Comando inviato!");
}


void setup() {
  Serial.begin(115200);
  
  pinMode(BOOT_BUTTON, INPUT_PULLUP);
  
  // Inizializza il dispositivo HID USB
  USB.begin();
  keyboard.begin();
  
  Serial.println("Tastiera programmabile pronta!");

  delay(2000);
  sendCommand();
  Serial.println("Testo inviato all'avvio!");
  

}

void loop() {
  int buttonState = digitalRead(BOOT_BUTTON);

  // TODO: add debounce, but for BOOT button maybe is unnecessary
  
    if (buttonState == LOW && lastButtonState == HIGH) {
      // Bottone premuto!
      delay(100);  // Anti-rimbalzo
      sendCommand();
      Serial.println("Testo inviato!");
    }
  
  lastButtonState = buttonState;

  delay(10);

}