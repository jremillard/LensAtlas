# Lithography lens for 248 nm, NA 0.6, example 7

- lens: US5808814A/example-7
- source: US5808814A
- example: Example 7, in text.md
- type: lithography, lenses
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 248 nm, by Nikon, from the patent
"Short wavelength projection optical system". All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 101.315 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 406.8004 | 13.2 | 1.50839 |  |
| 2 | 261.7001 | 7.79 | air |  |
| 3 | 419.3418 | 22.077 | 1.50839 |  |
| 4 | -487.5762 | 0.888 | air |  |
| 5 | 302.6092 | 22.271 | 1.50839 |  |
| 6 | -970.5439 | 0.5 | air |  |
| 7 | 188.3639 | 24.131 | 1.50839 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 156.4066 | 13.2 | 1.50839 |  |
| 10 | 91.4023 | 11.07 | air |  |
| 11 | 176.174 | 13.242 | 1.50839 |  |
| 12 | 98.5191 | 18.147 | air |  |
| 13 | 486.4538 | 13.2 | 1.50839 |  |
| 14 | 128.3436 | 19.474 | air |  |
| 15 | -148.9359 | 13.2 | 1.50839 |  |
| 16 | 282.0349 | 21.168 | air |  |
| 17 | -113.3427 | 13.205 | 1.50839 |  |
| 18 | -591.5183 | 9.481 | air |  |
| 19 | -241.0986 | 20.757 | 1.50839 |  |
| 20 | -149.1301 | 1.343 | air |  |
| 21 | -767.1261 | 25.531 | 1.50839 |  |
| 22 | -208.1746 | 0.5 | air |  |
| 23 | 496.175 | 40.582 | 1.50839 |  |
| 24 | -251.6479 | 0.5 | air |  |
| 25 | 250.5406 | 36.133 | 1.50839 |  |
| 26 | -915.0211 | 0.509 | air |  |
| 27 | 215.217 | 23.766 | 1.50839 |  |
| 28 | 566.5459 | 0.947 | air |  |
| 29 | 163.9259 | 32.534 | 1.50839 |  |
| 30 | 104.2115 | 32.16 | air |  |
| 31 | -237.2329 | 14.394 | 1.50839 |  |
| 32 | 142.3397 | 30.267 | air |  |
| 33 | -135.256 | 14.803 | 1.50839 |  |
| 34 | 772.2937 | 29.959 | air |  |
| 35 | infinity | 21.994 | air | stop |
| 36 | -1226.2055 | 25.988 | 1.50839 |  |
| 37 | -204.8952 | 0.5 | air |  |
| 38 | 734.4489 | 26.659 | 1.50839 |  |
| 39 | -430.4449 | 0.5 | air |  |
| 40 | 314.3788 | 33.736 | 1.50839 |  |
| 41 | -613.8078 | 15.134 | air |  |
| 42 | -224.8719 | 13.2 | 1.50839 |  |
| 43 | -362.5427 | 1.771 | air |  |
| 44 | 321.3405 | 36.356 | 1.50839 |  |
| 45 | -462.8995 | 0.5 | air |  |
| 46 | 121.8532 | 37.127 | 1.50839 |  |
| 47 | 444.1222 | 0.5 | air |  |
| 48 | 107.2585 | 22.132 | 1.50839 |  |
| 49 | 149.325 | 12.346 | air |  |
| 50 | 1314.4992 | 13.555 | 1.50839 |  |
| 51 | 60.233 | 10.045 | air |  |
| 52 | 92.2038 | 25.386 | 1.50839 |  |
| 53 | 66.7739 | 1.132 | air |  |
| 54 | 52.6255 | 21.574 | 1.50839 |  |
| 55 | 1108.853 | 17.121 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- The stop has a row of its own here, so the numbers behind it are one higher than in the patent.
- Field: 26.4 mm is the diameter on the wafer, printed for example 1. The height is half of it.
- With NA 0.6 the path difference on the axis is 0.12 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
