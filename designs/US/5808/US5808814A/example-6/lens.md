# Lithography lens for 248 nm, NA 0.6, example 6

- lens: US5808814A/example-6
- source: US5808814A
- example: Example 6, in text.md
- type: lithography, lenses
- elements: 25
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

- Object at a distance of 116.33 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9940 | 21.075 | 1.50839 |  |
| 2 | -248.4887 | 8.198 | air |  |
| 3 | 336.5503 | 20.761 | 1.50839 |  |
| 4 | -1124.2938 | 0.788 | air |  |
| 5 | 183.7585 | 21.971 | 1.50839 |  |
| 6 | 1033.126 | 0.5 | air |  |
| 7 | 134.2105 | 13.2 | 1.50839 |  |
| 8 | 87.401 | 9.239 | air |  |
| 9 | 137.9589 | 13.2 | 1.50839 |  |
| 10 | 89.7449 | 16.813 | air |  |
| 11 | -4452.5483 | 13.2 | 1.50839 |  |
| 12 | 121.2519 | 19.897 | air |  |
| 13 | -147.6844 | 13.2 | 1.50839 |  |
| 14 | 1164.5237 | 27.243 | air |  |
| 15 | -128.3377 | 13.2 | 1.50839 |  |
| 16 | -1059.8158 | 11.076 | air |  |
| 17 | -240.4526 | 20.904 | 1.50839 |  |
| 18 | -151.4361 | 0.736 | air |  |
| 19 | -990.5425 | 24.776 | 1.50839 |  |
| 20 | -234.0813 | 0.5 | air |  |
| 21 | 412.6743 | 39.639 | 1.50839 |  |
| 22 | -303.6065 | 0.5 | air |  |
| 23 | 259.0267 | 37.787 | 1.50839 |  |
| 24 | -670.6207 | 0.5 | air |  |
| 25 | 237.3712 | 22.511 | 1.50839 |  |
| 26 | 627.5033 | 0.5 | air |  |
| 27 | 154.1542 | 30.365 | 1.50839 |  |
| 28 | 106.385 | 31.852 | air |  |
| 29 | -213.5493 | 13.2 | 1.50839 |  |
| 30 | 128.0273 | 27.7 | air |  |
| 31 | -147.8348 | 15.548 | 1.50839 |  |
| 32 | 797.847 | 33.038 | air |  |
| 33 | infinity | 21.098 | air | stop |
| 34 | -810.3877 | 25.016 | 1.50839 |  |
| 35 | -203.8756 | 0.5 | air |  |
| 36 | 446.1791 | 30.359 | 1.50839 |  |
| 37 | -489.3865 | 0.5 | air |  |
| 38 | 256.9021 | 35.758 | 1.50839 |  |
| 39 | -987.1242 | 16.957 | air |  |
| 40 | -242.8093 | 13.2 | 1.50839 |  |
| 41 | -432.7711 | 0.5 | air |  |
| 42 | 297.6719 | 38.256 | 1.50839 |  |
| 43 | -445.5888 | 0.5 | air |  |
| 44 | 130.6978 | 33.678 | 1.50839 |  |
| 45 | 467.2291 | 0.5 | air |  |
| 46 | 125.4406 | 20.743 | 1.50839 |  |
| 47 | 181.591 | 12.694 | air |  |
| 48 | -1066.6382 | 37.762 | 1.50839 |  |
| 49 | 51.4183 | 9.83 | air |  |
| 50 | 50.2058 | 26.738 | 1.50839 |  |
| 51 | 643.238 | 15.465 | air |  |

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
- Misprint: the patent prints 154.9542 for the radius of the surface in row 27. With 154.1542 the
  printed magnification and image distance follow. It is used.
- The stop has a row of its own here, so the numbers behind it are one higher than in the patent.
- Field: 26.4 mm is the diameter on the wafer, printed for example 1. The height is half of it.
- With this correction the path difference on the axis at NA 0.6 is 0.037 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
