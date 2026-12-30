# Lithography lens for 436 nm, NA 0.18, example 2

- lens: US5260832A/example-2
- source: US5260832A
- example: Example 2, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 215.03
- magnification: 0.5
- numerical_aperture: 0.18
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

- Object at a distance of 336.094 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: image heights up to 50.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 427.197 | 15 | 1.57082 |  |
| 2 | 147.578 | 19.888 | 1.62364 |  |
| 3 | infinity | 3.75 | air |  |
| 4 | 156.4 | 15 | 1.62364 |  |
| 5 | 95.679 | 23.118 | air |  |
| 6 | -103.846 | 15 | 1.61529 |  |
| 7 | -90.413 | 9.643 | air |  |
| 8 | -83.274 | 27.219 | 1.59953 |  |
| 9 | 426.489 | 43.157 | 1.52613 |  |
| 10 | -159.199 | 44.347 | air |  |
| 11 | 825.646 | 22.442 | 1.63619 |  |
| 12 | -282.36 | 1.25 | air |  |
| 13 | 227.045 | 31.218 | 1.61529 |  |
| 14 | -749.008 | 43.166 | air |  |
| 15 | 184.718 | 30.14 | 1.52613 |  |
| 16 | -227.718 | 15 | 1.66362 |  |
| 17 | 132.563 | 121.146 | air |  |
| 18 | -101.157 | 15 | 1.58406 |  |
| 19 | 875 | 8.592 | air |  |
| 20 | -475.291 | 20 | 1.71221 |  |
| 21 | -214.958 | 1.25 | air |  |
| 22 | 167.754 | 33.383 | 1.54529 |  |
| 23 | -449.144 | 1.25 | air |  |
| 24 | 490.443 | 21.25 | 1.71221 |  |
| 25 | -847.568 | 1.25 | air |  |
| 26 | 269.443 | 20 | 1.71221 |  |
| 27 | infinity | 7.338 | air |  |
| 28 | -386.59 | 15 | 1.52613 |  |
| 29 | 875 | 11.61 | air |  |
| 30 | -208.684 | 12.5 | 1.52613 |  |
| 31 | infinity | 15 | air |  |

The number in the material column is the index at 436 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 215.03 | mm | 0.86 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 10 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.18. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints R17 = 133.563. With 132.563 the printed focal length, magnification
  and image distance follow and the light on the axis meets in one point. 132.563 is used.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With this correction the path difference on the axis at NA 0.18 is 0.043 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
