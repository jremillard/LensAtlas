# Lithography lens for 436 nm, NA 0.2, example 1

- lens: US5260832A/example-1
- source: US5260832A
- example: Example 1, in text.md
- type: lithography, lenses
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 211.48
- magnification: 0.5
- numerical_aperture: 0.2
- wavelength_um: 0.436
- reading: AI

## Description

A reduction lens for wafer steppers with light of 436 nm, by Olympus Optical, from the patent
"Projection lens system". Several kinds of glass are used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 436 nm, the wavelength of the lens.

## System

- Object at a distance of 363.015 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Numerical aperture at the object 0.1.
- Field: image heights up to 37.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.079 | 17.5 | 1.69299 |  |
| 2 | 138.498 | 8.846 | air |  |
| 3 | 507.317 | 17.5 | 1.71756 |  |
| 4 | infinity | 21.215 | air |  |
| 5 | -129.056 | 41.301 | 1.59953 |  |
| 6 | 239.801 | 39.464 | 1.52613 |  |
| 7 | -201.485 | 12.896 | air |  |
| 8 | infinity | 22.5 | 1.52613 |  |
| 9 | -394.84 | 1.25 | air |  |
| 10 | 292.481 | 25 | 1.52613 |  |
| 11 | -610.192 | 1.25 | air |  |
| 12 | 250.061 | 27.5 | 1.52613 |  |
| 13 | -746.631 | 35.913 | air |  |
| 14 | 165.337 | 39.178 | 1.52613 |  |
| 15 | -178.43 | 13.75 | 1.59953 |  |
| 16 | 103.371 | 99.911 | air |  |
| 17 | -97.752 | 10 | 1.54529 |  |
| 18 | 343.137 | 13.691 | air |  |
| 19 | -341.327 | 18.75 | 1.71221 |  |
| 20 | -155.958 | 35.863 | air |  |
| 21 | 132.625 | 27.5 | 1.52613 |  |
| 22 | infinity | 1.25 | air |  |
| 23 | 239.402 | 20 | 1.61529 |  |
| 24 | infinity | 1.25 | air |  |
| 25 | 219.047 | 48.519 | 1.61529 |  |
| 26 | infinity | 7.014 | air |  |
| 27 | -234.923 | 10 | 1.71756 |  |
| 28 | 259.518 | 18.185 | air |  |

The number in the material column is the index at 436 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 211.48 | mm | 0.846 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 8 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.2. The one at the object is
  calculated with the magnification.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With NA 0.2 the path difference on the axis is 0.058 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
