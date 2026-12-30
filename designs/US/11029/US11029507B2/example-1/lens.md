# Microscope objective with camera lens, 10x, for large fields, 25 elements

- lens: US11029507B2/example-1
- source: US11029507B2
- example: Example 1, table 1 in text.md
- type: microscope objective
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A dry microscope lens by Olympus with a variable stop, made to scan samples in pieces with a camera.
A first group sends out parallel light and a second group forms the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.916933 from surface 1.
- Stop: surface 16.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.2327 | 9.2968 | 1.883 / 40.76 |  |
| 2 | -15.4571 | 0.2424 | air |  |
| 3 | -28.8411 | 9.4622 | 1.43875 / 94.66 |  |
| 4 | -14.3165 | 0.2 | air |  |
| 5 | -62.0701 | 6.02 | 1.43875 / 94.66 |  |
| 6 | -27.8738 | 0.2 | air |  |
| 7 | -1096.6506 | 6.8118 | 1.43875 / 94.66 |  |
| 8 | -42.4702 | 0.2 | air |  |
| 9 | 9291.3843 | 12.8532 | 1.43875 / 94.66 |  |
| 10 | -25.3849 | 3 | 1.63775 / 42.41 |  |
| 11 | 144.6885 | 12.001 | 1.43875 / 94.66 |  |
| 12 | -39.5201 | 0.2 | air |  |
| 13 | 95.234 | 3 | 1.63775 / 42.41 |  |
| 14 | 40.3103 | 13.4871 | 1.43875 / 94.66 |  |
| 15 | -70.6084 | 0.11 | air |  |
| 16 | infinity | 5 | air | stop |
| 17 | 176.3671 | 3 | 1.63775 / 42.41 |  |
| 18 | 33.3026 | 9.7525 | 1.43875 / 94.66 |  |
| 19 | -189.2251 | 0.8852 | air |  |
| 20 | -412.4946 | 3 | 1.673 / 38.15 |  |
| 21 | 125.3108 | 0.2 | air |  |
| 22 | 34.1104 | 6.2868 | 1.48749 / 70.23 |  |
| 23 | 20.3892 | 17.621 | 1.738 / 32.26 |  |
| 24 | 26.4175 | 9.1703 | air |  |
| 25 | 35.4405 | 3.1972 | 1.63775 / 42.41 |  |
| 26 | 270.1694 | 0.2 | air |  |
| 27 | 36.1718 | 2 | 1.497 / 81.54 |  |
| 28 | 42.6134 | 5.1879 | air |  |
| 29 | -15.5207 | 2 | 1.497 / 81.54 |  |
| 30 | 16.5194 | 3.4395 | 1.63775 / 42.41 |  |
| 31 | 47.526 | 110 | air |  |
| 32 | 97.5476 | 9 | 1.48749 / 70.23 |  |
| 33 | infinity | 9.72 | air |  |
| 34 | -53.1641 | 10.2937 | 1.65412 / 39.68 |  |
| 35 | -175.5686 | 10.6875 | 1.5927 / 35.31 |  |
| 36 | -58.8915 | 1.125 | air |  |
| 37 | 106.7231 | 13.59 | 1.497 / 81.54 |  |
| 38 | -130.0601 | 6.075 | 1.65412 / 39.68 |  |
| 39 | 67.3672 | 1.8225 | air |  |
| 40 | 76.0016 | 12.465 | 1.43875 / 94.93 |  |
| 41 | -222.9131 | 2.3287 | air |  |
| 42 | 77.3764 | 10.6875 | 1.48749 / 70.23 |  |
| 43 | infinity | 68.6584 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 68.6584 | mm | 0.275 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- No focal length, magnification or numerical aperture is printed in the text for this example.

## Notes

- The patent does not print the distance of the specimen. 1.917 mm in air is calculated from the
  printed distance of the image. The magnification is then exactly 10.000, which shows that the lens
  has 10x and works in air.
- Stop: surface 16 is the only plane in air inside the lens; it is the variable stop that the text
  puts behind the first two cemented lenses.
- The table was read by an AI from the text of the patent and traced before it was taken.
