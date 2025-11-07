import RPi.GPIO as GPIO
import time

# Set the GPIO mode to BCM for Broadcom pin numbering
GPIO.setmode(GPIO.BCM)

# Define the GPIO pin connected to the LED
LED_PIN = 6

# Set up the GPIO pin as an output
GPIO.setup(LED_PIN, GPIO.OUT)

try:
    print("Turning LED on pin {LED_PIN} ON")
    GPIO.output(LED_PIN, GPIO.HIGH)  # Turn the LED ON (set pin to HIGH)
    time.sleep(2)  # Wait for 2 seconds

    print("Turning LED on pin {LED_PIN} OFF")
    GPIO.output(LED_PIN, GPIO.LOW)   # Turn the LED OFF (set pin to LOW)
    time.sleep(2)  # Wait for 2 seconds

    print("Turning LED on pin {LED_PIN} ON again")
    GPIO.output(LED_PIN, GPIO.HIGH)
    time.sleep(2)

    print("Turning LED on pin {LED_PIN} OFF again")
    GPIO.output(LED_PIN, GPIO.LOW)

except KeyboardInterrupt:
    # Handle Ctrl+C gracefully
    print("\nProgram interrupted by user.")

finally:
    # Clean up GPIO settings to release the pins
    GPIO.cleanup()
    print("GPIO cleanup complete.")

