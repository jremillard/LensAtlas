# Lithography lens for 248 nm, NA 0.48, example 8

- lens: US5260832A/example-8
- source: US5260832A
- example: Example 8, in text.md
- type: lithography, lenses
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 91.09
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

- Object at a distance of 136.341 from surface 1.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 18.1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1332.715 | 19.816 | 1.50838 |  |
| 2 | -565.036 | 0.125 | air |  |
| 3 | 1213.556 | 12.5 | 1.50838 |  |
| 4 | 178.094 | 17.614 | air |  |
| 5 | 1737.407 | 12.5 | 1.50838 |  |
| 6 | 217.577 | 68.375 | air |  |
| 7 | 398.868 | 27.7 | 1.50838 |  |
| 8 | -414.411 | 0.125 | air |  |
| 9 | 273.365 | 24.06 | 1.50838 |  |
| 10 | -694.657 | 0.125 | air |  |
| 11 | 214.7 | 32.882 | 1.50838 |  |
| 12 | -521.898 | 1.06 | air |  |
| 13 | 3636.652 | 12.5 | 1.50838 |  |
| 14 | 85.823 | 31.825 | air |  |
| 15 | -124.767 | 12.5 | 1.50838 |  |
| 16 | 151.401 | 19.805 | air |  |
| 17 | 1233.963 | 13.092 | 1.50838 |  |
| 18 | -631.567 | 15.843 | air |  |
| 19 | 703.428 | 17.03 | 1.50838 |  |
| 20 | -402.53 | 0.125 | air |  |
| 21 | 442.276 | 29.028 | 1.50838 |  |
| 22 | -180.319 | 52.693 | air |  |
| 23 | 362.711 | 12.5 | 1.50838 |  |
| 24 | 118.168 | 25.749 | air |  |
| 25 | -100.287 | 39.227 | 1.50838 |  |
| 26 | 1003.801 | 37.669 | air |  |
| 27 | -1240.566 | 40.379 | 1.50838 |  |
| 28 | -203.209 | 0.404 | air |  |
| 29 | 1276.499 | 30.364 | 1.50838 |  |
| 30 | -257.384 | 0.125 | air |  |
| 31 | 321.056 | 29.361 | 1.50838 |  |
| 32 | -691.355 | 0.125 | air |  |
| 33 | 172.662 | 30.058 | 1.50838 |  |
| 34 | 466.284 | 0.125 | air |  |
| 35 | 119.054 | 55.556 | 1.50838 |  |
| 36 | 70.157 | 26.68 | air |  |
| 37 | -1400.393 | 12.5 | 1.50838 |  |
| 38 | 1663.52 | 0.125 | air |  |
| 39 | 60.955 | 14.621 | 1.50838 |  |
| 40 | 62.656 | 11.601 | air |  |
| 41 | 137.312 | 28.753 | 1.50838 |  |
| 42 | 131.425 | 0.125 | air |  |
| 43 | 68.465 | 18.479 | 1.50838 |  |
| 44 | 434.028 | 2.997 | air |  |
| 45 | -244.457 | 10 | 1.50838 |  |
| 46 | -4672.849 | 14.812 | air |  |

The number in the material column is the index at 248 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.09 | mm | 0.364 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 26 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.48. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints D25 = 38.227. With 39.227 the printed focal length, magnification and
  image distance follow and the light on the axis meets in one point. 39.227 is used.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With this correction the path difference on the axis at NA 0.48 is 0.083 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
