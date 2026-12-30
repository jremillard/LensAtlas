# Lithography lens for 248 nm, NA 0.48, example 9

- lens: US5260832A/example-9
- source: US5260832A
- example: Example 9, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1301.98
- magnification: 0.2
- numerical_aperture: 0.48
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers with light of 248 nm, by Olympus Optical, from the patent
"Projection lens system". All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 163.364 from surface 1.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 14.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 785.237 | 10 | 1.50838 |  |
| 2 | 226.496 | 35.207 | air |  |
| 3 | 338.103 | 33.199 | 1.50838 |  |
| 4 | -427.697 | 0.1 | air |  |
| 5 | 220.682 | 32.878 | 1.50838 |  |
| 6 | -1689.44 | 0.1 | air |  |
| 7 | 538.565 | 16.636 | 1.50838 |  |
| 8 | -2998.116 | 42.31 | air |  |
| 9 | 1798.948 | 43.869 | 1.50838 |  |
| 10 | 86.594 | 28.437 | air |  |
| 11 | -191.459 | 10 | 1.50838 |  |
| 12 | -365.426 | 6.206 | air |  |
| 13 | 205.426 | 21.847 | 1.50838 |  |
| 14 | -235.078 | 0.1 | air |  |
| 15 | 140.249 | 29.042 | 1.50838 |  |
| 16 | 71.962 | 23.223 | air |  |
| 17 | -103.352 | 10 | 1.50838 |  |
| 18 | 291.836 | 21.563 | air |  |
| 19 | -169.64 | 13.859 | 1.50838 |  |
| 20 | -146.345 | 1.26 | air |  |
| 21 | 548.483 | 14.13 | 1.50838 |  |
| 22 | -286.748 | 0.1 | air |  |
| 23 | 370.41 | 17.795 | 1.50838 |  |
| 24 | -192.733 | 0.1 | air |  |
| 25 | 289.711 | 46.19 | 1.50838 |  |
| 26 | 98.118 | 23.251 | air |  |
| 27 | -93.137 | 27.168 | 1.50838 |  |
| 28 | 696.41 | 35.1 | air |  |
| 29 | -2198.585 | 41.2 | 1.50838 |  |
| 30 | -183.512 | 5.455 | air |  |
| 31 | 960.84 | 28 | 1.50838 |  |
| 32 | -248.042 | 0.1 | air |  |
| 33 | 283.931 | 29.471 | 1.50838 |  |
| 34 | -582.356 | 0.1 | air |  |
| 35 | 149.928 | 37.042 | 1.50838 |  |
| 36 | 467.49 | 0.481 | air |  |
| 37 | 97.951 | 50 | 1.50838 |  |
| 38 | 62.066 | 20.697 | air |  |
| 39 | 8857.666 | 10 | 1.50838 |  |
| 40 | 239.275 | 0.1 | air |  |
| 41 | 86.347 | 11.242 | 1.50838 |  |
| 42 | 117.96 | 0.1 | air |  |
| 43 | 96.904 | 19.741 | 1.50838 |  |
| 44 | 79.928 | 1.583 | air |  |
| 45 | 61.664 | 14.024 | 1.50838 |  |
| 46 | 2778.127 | 2.29 | air |  |
| 47 | -193.684 | 9 | 1.50838 |  |
| 48 | 543.831 | 12.42 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1301.98 | mm | 5.21 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 28 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.48. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With NA 0.48 the path difference on the axis is 0.089 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
