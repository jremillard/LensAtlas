# Lithography lens for 365 nm, NA 0.42, example 4

- lens: US5260832A/example-4
- source: US5260832A
- example: Example 4, in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 131.35
- magnification: 0.2001
- numerical_aperture: 0.42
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

- Object at a distance of 233.494 from surface 1.
- Stop: not given in the text. Use surface 26. No expected value depends on it.
- Numerical aperture at the object 0.084042.
- Field: image heights up to 17.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.014 | 1.66650 |  |
| 2 | -540.172 | 0.502 | air |  |
| 3 | 314.013 | 23.561 | 1.53607 |  |
| 4 | -1052.536 | 0.5 | air |  |
| 5 | 141.696 | 28.894 | 1.66650 |  |
| 6 | 250.725 | 16.2 | 1.62647 |  |
| 7 | 82.055 | 23.237 | air |  |
| 8 | -248.492 | 9.743 | 1.53607 |  |
| 9 | 155.078 | 42.165 | air |  |
| 10 | 1411.311 | 43.265 | 1.53607 |  |
| 11 | -197.016 | 0.72 | air |  |
| 12 | 1887.223 | 9.992 | 1.53607 |  |
| 13 | 128.923 | 26.295 | air |  |
| 14 | -82.854 | 29.985 | 1.63595 |  |
| 15 | 179.127 | 52.329 | 1.53607 |  |
| 16 | -153.936 | 12.067 | air |  |
| 17 | -405.392 | 21.223 | 1.53607 |  |
| 18 | -236.191 | 0.166 | air |  |
| 19 | 487.323 | 26.099 | 1.53607 |  |
| 20 | -468.313 | 39.652 | air |  |
| 21 | 304.311 | 33.362 | 1.53607 |  |
| 22 | -716.692 | 0.627 | air |  |
| 23 | 230.393 | 30.35 | 1.53607 |  |
| 24 | -1013.566 | 2.491 | air |  |
| 25 | 129.171 | 45.421 | 1.53607 |  |
| 26 | -265.302 | 10.087 | 1.61936 |  |
| 27 | 80.35 | 46.038 | air |  |
| 28 | -127.941 | 9.788 | 1.62757 |  |
| 29 | 151.523 | 5.853 | air |  |
| 30 | 409.679 | 32.322 | 1.53607 |  |
| 31 | -196.968 | 3.703 | air |  |
| 32 | 87.936 | 49.116 | 1.53607 |  |
| 33 | -552.433 | 0.642 | air |  |
| 34 | 88.909 | 31.195 | 1.53607 |  |
| 35 | infinity | 3.982 | air |  |
| 36 | -171.383 | 10.117 | 1.66651 |  |
| 37 | infinity | 19.762 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 131.35 | mm | 0.525 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 26 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.42. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints R14 = -83.854. With -82.854 the printed focal length, magnification
  and image distance follow and the light on the axis meets in one point. -82.854 is used.
- Magnification: not printed in the table. It follows from the table and is used for the numerical
  aperture at the object.
- With this correction the path difference on the axis at NA 0.42 is 0.093 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
