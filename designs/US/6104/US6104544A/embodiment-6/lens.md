# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 6

- lens: US6104544A/embodiment-6
- source: US6104544A
- example: Table 11, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.55
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Exposure apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.

## System

- Object at a distance of 105.91377 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 723.70616 | 28 | 1.50839 |  |
| 2 | -571.49375 | 1.98414 | air |  |
| 3 | -8427.42 | 20 | 1.50839 |  |
| 4 | 324.06902 | 8.06076 | air |  |
| 5 | 360.49965 | 28 | 1.50839 |  |
| 6 | -432.97519 | 1.01484 | air |  |
| 7 | 397.09644 | 27 | 1.50839 |  |
| 8 | -826.03537 | 0.88781 | air |  |
| 9 | 214.74356 | 31 | 1.50839 |  |
| 10 | 110.51666 | 24.0375 | air |  |
| 11 | 229.41181 | 26 | 1.50839 |  |
| 12 | -396.60684 | 1.12963 | air |  |
| 13 | -1014.38 | 17 | 1.50839 |  |
| 14 | 137.92108 | 18.76756 | air |  |
| 15 | -418.59453 | 12.9 | 1.50839 |  |
| 16 | 138.9055 | 26.88587 | air |  |
| 17 | -133.71351 | 15 | 1.50839 |  |
| 18 | 561.20342 | 52.51989 | air |  |
| 19 | 1381.31 | 35 | 1.50839 |  |
| 20 | -188.68876 | 14.8549 | air |  |
| 21 | -134.03581 | 22.8 | 1.50839 |  |
| 22 | -198.68592 | 2.89585 | air |  |
| 23 | -3029.37 | 27 | 1.50839 |  |
| 24 | -333.96362 | 2.88769 | air |  |
| 25 | 905.64444 | 28 | 1.50839 |  |
| 26 | -611.80428 | 2.47699 | air |  |
| 27 | 254.70879 | 30 | 1.50839 |  |
| 28 | 3936.53 | 1.6192 | air |  |
| 29 | 239.51669 | 31 | 1.50839 |  |
| 30 | -1238.94 | 5.60156 | air |  |
| 31 | -2379.42 | 21 | 1.50839 |  |
| 32 | 150.42879 | 9.7351 | air |  |
| 33 | 209.20275 | 16.9916 | 1.50839 |  |
| 34 | 149.68297 | 31.54706 | air |  |
| 35 | -199.55198 | 15.90229 | 1.50839 |  |
| 36 | 341.763 | 41.18 | air |  |
| 37 | infinity | 16.52389 | air | stop |
| 38 | -170.753 | 18 | 1.50839 |  |
| 39 | -3700.61 | 6.28293 | air |  |
| 40 | -1025.75 | 23 | 1.50839 |  |
| 41 | -212.37919 | 1.14438 | air |  |
| 42 | -3009.97 | 23 | 1.50839 |  |
| 43 | -312.33647 | 2.89661 | air |  |
| 44 | 401.05778 | 37 | 1.50839 |  |
| 45 | -361.42967 | 12.47918 | air |  |
| 46 | -231.65257 | 27 | 1.50839 |  |
| 47 | -319.51171 | 1.23912 | air |  |
| 48 | 355.64919 | 25 | 1.50839 |  |
| 49 | 3678.53 | 4.82925 | air |  |
| 50 | 177.43453 | 32 | 1.50839 |  |
| 51 | 553.98339 | 3.26768 | air |  |
| 52 | 137.68248 | 39.9 | 1.50839 |  |
| 53 | 330.86342 | 9.82671 | air |  |
| 54 | 587.42747 | 23 | 1.50839 |  |
| 55 | 81.23164 | 7.04896 | air |  |
| 56 | 93.74477 | 71 | 1.50839 |  |
| 57 | 1555.43 | 28.96856 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.55. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 31.2 mm.
- Stop: the text puts it in the air gap after surface 36, without a distance. The table here has it
  41.18 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.55 the path difference on the axis is 0.012 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
