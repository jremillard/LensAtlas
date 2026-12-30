# Lithography lens for 248 nm, NA 0.48, example 7

- lens: US5260832A/example-7
- source: US5260832A
- example: Example 7, in text.md
- type: lithography, lenses
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 92.56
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

- Object at a distance of 150 from surface 1.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 18.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1439.092 | 13.876 | 1.50838 |  |
| 2 | -960.36 | 0.125 | air |  |
| 3 | 666.083 | 12.5 | 1.50838 |  |
| 4 | 182.084 | 14.112 | air |  |
| 5 | 1896.2 | 12.5 | 1.50838 |  |
| 6 | 212.178 | 66.696 | air |  |
| 7 | 383.213 | 26.225 | 1.50838 |  |
| 8 | -405.603 | 0.125 | air |  |
| 9 | 278.896 | 25.759 | 1.50838 |  |
| 10 | -671.954 | 0.125 | air |  |
| 11 | 212.136 | 33.976 | 1.50838 |  |
| 12 | -543.385 | 0.125 | air |  |
| 13 | 2010.73 | 12.5 | 1.50838 |  |
| 14 | 84.549 | 33.039 | air |  |
| 15 | -124.255 | 12.5 | 1.50838 |  |
| 16 | 152.113 | 19.745 | air |  |
| 17 | 1275.45 | 13.05 | 1.50838 |  |
| 18 | -627.003 | 15.823 | air |  |
| 19 | 732.677 | 17.262 | 1.50838 |  |
| 20 | -393.765 | 0.125 | air |  |
| 21 | 449.22 | 26.819 | 1.50838 |  |
| 22 | -178.779 | 53.499 | air |  |
| 23 | 365.033 | 12.5 | 1.50838 |  |
| 24 | 118.635 | 25.3 | air |  |
| 25 | -99.983 | 38.782 | 1.50838 |  |
| 26 | 1359.503 | 37.528 | air |  |
| 27 | -922.878 | 40.11 | 1.50838 |  |
| 28 | -201.836 | 0.125 | air |  |
| 29 | 1275.499 | 29.638 | 1.50838 |  |
| 30 | -257.024 | 0.125 | air |  |
| 31 | 326.989 | 30.482 | 1.50838 |  |
| 32 | -661.938 | 0.125 | air |  |
| 33 | 177.265 | 26.48 | 1.50838 |  |
| 34 | 500.907 | 0.125 | air |  |
| 35 | 121.991 | 61.152 | 1.50838 |  |
| 36 | 70.628 | 26.894 | air |  |
| 37 | -1299.508 | 12.5 | 1.50838 |  |
| 38 | 2084.322 | 0.125 | air |  |
| 39 | 60.854 | 14.152 | 1.50838 |  |
| 40 | 62.437 | 11.022 | air |  |
| 41 | 134.373 | 27.397 | 1.50838 |  |
| 42 | 133.048 | 0.125 | air |  |
| 43 | 68.073 | 16.337 | 1.50838 |  |
| 44 | 356.069 | 3.427 | air |  |
| 45 | -286.67 | 10 | 1.50838 |  |
| 46 | 7501.444 | 15.046 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 92.56 | mm | 0.37 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 26 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.48. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With NA 0.48 the path difference on the axis is 0.11 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
