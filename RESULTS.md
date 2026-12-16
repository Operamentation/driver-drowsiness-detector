# Results (from project report)

## Test cases
| ID | Scenario | Expected output | Result |
|---|---|---|---|
| TC01 | Driver's eyes open, normal face position | No alert triggered | Pass |
| TC02 | Eyes closed for more than 2 seconds | Alarm sound/vibration alert | Pass |
| TC03 | Frequent blinking detected | Warning alert triggered | Pass |
| TC04 | Yawning detected with mouth open | Warning alert triggered | Pass |
| TC05 | Head tilting downwards for a few seconds | Alarm sound/vibration alert | Pass |
| TC06 | Poor lighting conditions (night driving) | System detects face and works properly | Pass |
| TC07 | Driver wearing sunglasses | System still detects head movements and alerts | Pass |
| TC08 | Passenger detected instead of the driver | No unnecessary alerts triggered | Pass |

All 8 test cases passed in the project report.

## Reported accuracy
95% accuracy in real-world tests, with an average response time of about
2 seconds from detection to alert (project report conclusion, confirmed by
the author). The trained model file (model.h5) is not included in this
repository.
