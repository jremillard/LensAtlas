# Lithography lens for 365 nm, NA 0.45, example 6

- lens: US5260832A/example-6
- source: US5260832A
- example: Example 6, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 125.49
- magnification: 0.2004
- numerical_aperture: 0.45
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for wafer steppers with light of 365 nm, by Olympus Optical, from the patent
"Projection lens system". Several kinds of glass are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 49.834 from surface 1.
- Stop: not given in the text. Use surface 34. No expected value depends on it.
- Numerical aperture at the object 0.09018.
- Field: image heights up to 20.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.112 | 65.605 | 1.62743 |  |
| 2 | 887.936 | 3.384 | air |  |
| 3 | 1461.62 | 13.289 | 1.64868 |  |
| 4 | 137.202 | 32.228 | air |  |
| 5 | -467.702 | 13.289 | 1.58675 |  |
| 6 | 314.339 | 38.655 | air |  |
| 7 | 564.42 | 29.068 | 1.66640 |  |
| 8 | -333.913 | 0.166 | air |  |
| 9 | 290.824 | 25.751 | 1.66640 |  |
| 10 | -1710.394 | 0.166 | air |  |
| 11 | 144.337 | 26.999 | 1.66640 |  |
| 12 | 424.669 | 13.289 | 1.62743 |  |
| 13 | 80.696 | 25.985 | air |  |
| 14 | -1722.441 | 13.289 | 1.53577 |  |
| 15 | 278.635 | 27.968 | air |  |
| 16 | -202.476 | 30.05 | 1.53577 |  |
| 17 | -140.629 | 0.532 | air |  |
| 18 | -363.277 | 13.289 | 1.62743 |  |
| 19 | 218.903 | 29.504 | air |  |
| 20 | -83.243 | 13.289 | 1.66640 |  |
| 21 | 283.775 | 54.746 | 1.53577 |  |
| 22 | -148.014 | 0.238 | air |  |
| 23 | -1124.876 | 22.658 | 1.53577 |  |
| 24 | -318.918 | 0.166 | air |  |
| 25 | -1458.495 | 24.222 | 1.53577 |  |
| 26 | -330.471 | 0.166 | air |  |
| 27 | 755.829 | 36.611 | 1.62743 |  |
| 28 | -278.914 | 0.166 | air |  |
| 29 | 255.07 | 29.666 | 1.62743 |  |
| 30 | 5559.544 | 0.252 | air |  |
| 31 | 142.643 | 73.127 | 1.53577 |  |
| 32 | -338.766 | 13.289 | 1.63609 |  |
| 33 | 83.174 | 19.323 | air |  |
| 34 | -230.675 | 13.289 | 1.63609 |  |
| 35 | 165.095 | 6.212 | air |  |
| 36 | 966.343 | 46.467 | 1.66645 |  |
| 37 | -306.352 | 0.166 | air |  |
| 38 | 153.907 | 90.916 | 1.62743 |  |
| 39 | 384.718 | 0.166 | air |  |
| 40 | 95.792 | 26.859 | 1.53577 |  |
| 41 | infinity | 0.166 | air |  |
| 42 | 98.954 | 51.658 | 1.61935 |  |
| 43 | 926.333 | 3.877 | air |  |
| 44 | -272.35 | 13.289 | 1.66640 |  |
| 45 | infinity | 6.744849 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 125.49 | mm | 0.502 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 34 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.45. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- Last thickness: the patent prints 6.644. The paraxial image of the table lies at 6.7448, and the
  last thickness is that.
- With NA 0.45 the path difference on the axis is 0.94 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
