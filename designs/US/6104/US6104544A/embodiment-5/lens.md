# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 5

- lens: US6104544A/embodiment-5
- source: US6104544A
- example: Table 9, in text.md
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

- Object at a distance of 105.99385 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 723.32335 | 28 | 1.50839 |  |
| 2 | -571.27029 | 2 | air |  |
| 3 | -8470.94995 | 20 | 1.50839 |  |
| 4 | 324.13159 | 7.92536 | air |  |
| 5 | 360.4411 | 28 | 1.50839 |  |
| 6 | -432.97069 | 1.0475 | air |  |
| 7 | 397.04484 | 27 | 1.50839 |  |
| 8 | -825.96923 | 0.97572 | air |  |
| 9 | 214.74004 | 31 | 1.50839 |  |
| 10 | 110.51892 | 24.04713 | air |  |
| 11 | 229.41181 | 26 | 1.50839 |  |
| 12 | -396.52854 | 1.10686 | air |  |
| 13 | -1014.34 | 17 | 1.50839 |  |
| 14 | 137.90605 | 18.767 | air |  |
| 15 | -418.55207 | 12.9 | 1.50839 |  |
| 16 | 138.89479 | 26.88549 | air |  |
| 17 | -133.71351 | 15 | 1.50839 |  |
| 18 | 561.35918 | 52.53782 | air |  |
| 19 | 1381.31 | 35 | 1.50839 |  |
| 20 | -188.69074 | 14.91509 | air |  |
| 21 | -134.03345 | 22.8 | 1.50839 |  |
| 22 | -198.6918 | 2.79782 | air |  |
| 23 | -3029.37 | 27 | 1.50839 |  |
| 24 | -333.96362 | 2.87255 | air |  |
| 25 | 905.53484 | 28 | 1.50839 |  |
| 26 | -611.80005 | 2.4978 | air |  |
| 27 | 254.70879 | 30 | 1.50839 |  |
| 28 | 3936.53 | 1.64701 | air |  |
| 29 | 239.51669 | 31 | 1.50839 |  |
| 30 | -1238.94 | 5.60527 | air |  |
| 31 | -2379.42001 | 21 | 1.50839 |  |
| 32 | 150.43068 | 9.7689 | air |  |
| 33 | 209.21387 | 17 | 1.50839 |  |
| 34 | 149.67785 | 31.54706 | air |  |
| 35 | -199.55198 | 15.9 | 1.50839 |  |
| 36 | 341.763 | 41.13 | air |  |
| 37 | infinity | 16.5788 | air | stop |
| 38 | -170.753 | 18 | 1.50839 |  |
| 39 | -3700.60999 | 6.28784 | air |  |
| 40 | -1025.75 | 23 | 1.50839 |  |
| 41 | -212.37919 | 1.14438 | air |  |
| 42 | -3009.97 | 23 | 1.50839 |  |
| 43 | -312.33647 | 2.92283 | air |  |
| 44 | 401.05778 | 37 | 1.50839 |  |
| 45 | -361.42967 | 12.43498 | air |  |
| 46 | -231.63315 | 27 | 1.50839 |  |
| 47 | -319.48896 | 1.10071 | air |  |
| 48 | 355.64919 | 25 | 1.50839 |  |
| 49 | 3678.53 | 4.83032 | air |  |
| 50 | 177.43364 | 32 | 1.50839 |  |
| 51 | 553.83964 | 3.29194 | air |  |
| 52 | 137.68248 | 39.9 | 1.50839 |  |
| 53 | 330.86342 | 9.82671 | air |  |
| 54 | 587.42747 | 23 | 1.50839 |  |
| 55 | 81.23164 | 7.04896 | air |  |
| 56 | 93.74477 | 71 | 1.50839 |  |
| 57 | 1555.42999 | 28.96856 | air |  |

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
  41.13 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.55 the path difference on the axis is 0.019 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
