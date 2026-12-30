# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 2

- lens: US6104544A/embodiment-2
- source: US6104544A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 29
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

- Object at a distance of 103.54346 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2191.4599 | 23 | 1.50839 |  |
| 2 | -443.19378 | 18.81278 | air |  |
| 3 | 372.47246 | 20 | 1.50839 |  |
| 4 | 259.89086 | 7.92536 | air |  |
| 5 | 296.05557 | 26 | 1.50839 |  |
| 6 | -527.24081 | 1.0475 | air |  |
| 7 | 478.04893 | 27 | 1.50839 |  |
| 8 | -948.34609 | 0.97572 | air |  |
| 9 | 210.20717 | 24 | 1.50839 |  |
| 10 | 107.85292 | 24.04713 | air |  |
| 11 | 214.186 | 26 | 1.50839 |  |
| 12 | -438.52759 | 1.10686 | air |  |
| 13 | -1434.49001 | 17 | 1.50839 |  |
| 14 | 132.17373 | 18.767 | air |  |
| 15 | -370.22109 | 12.9 | 1.50839 |  |
| 16 | 137.36441 | 26.88549 | air |  |
| 17 | -131.18161 | 15 | 1.50839 |  |
| 18 | 450.35044 | 53.03407 | air |  |
| 19 | 1459.21001 | 35 | 1.50839 |  |
| 20 | -182.99101 | 14.91509 | air |  |
| 21 | -132.88561 | 22.8 | 1.50839 |  |
| 22 | -199.28914 | 2.79782 | air |  |
| 23 | -5536.72998 | 27 | 1.50839 |  |
| 24 | -310.674563 | 2.87255 | air |  |
| 25 | 528.12523 | 28 | 1.50839 |  |
| 26 | -1200.55 | 2.4978 | air |  |
| 27 | 320.15215 | 30 | 1.50839 |  |
| 28 | -2820.19 | 1.64701 | air |  |
| 29 | 239.46093 | 31 | 1.50839 |  |
| 30 | -2425.69 | 5.60527 | air |  |
| 31 | infinity | 21 | 1.50839 |  |
| 32 | 148.13116 | 9.7689 | air |  |
| 33 | 207.41773 | 17 | 1.50839 |  |
| 34 | 155.42831 | 31.54706 | air |  |
| 35 | -218.29971 | 15.9 | 1.50839 |  |
| 36 | 304.21175 | 41.94 | air |  |
| 37 | infinity | 14.80759 | air | stop |
| 38 | -175.66635 | 18 | 1.50839 |  |
| 39 | -1130.86 | 6.28784 | air |  |
| 40 | -485.73656 | 23 | 1.50839 |  |
| 41 | -216.43349 | 1.14438 | air |  |
| 42 | 2806.14999 | 23 | 1.50839 |  |
| 43 | -316.0062 | 2.92283 | air |  |
| 44 | 437.4341 | 38 | 1.50839 |  |
| 45 | -355.32964 | 11.43498 | air |  |
| 46 | -235.73758 | 27 | 1.50839 |  |
| 47 | -360.50104 | 1.10071 | air |  |
| 48 | 410.57953 | 25 | 1.50839 |  |
| 49 | -3698.22 | 4.83032 | air |  |
| 50 | 178.15299 | 32 | 1.50839 |  |
| 51 | 506.53177 | 3.29194 | air |  |
| 52 | 137.46544 | 39.9 | 1.50839 |  |
| 53 | 328.51597 | 9.82671 | air |  |
| 54 | 544.32105 | 23 | 1.50839 |  |
| 55 | 81.70638 | 7.04896 | air |  |
| 56 | 92.8152 | 34 | 1.50839 |  |
| 57 | 511.57718 | 2 | air |  |
| 58 | 482.15006 | 35 | 1.50839 |  |
| 59 | 1631.3 | 29.06029 | air |  |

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
  41.94 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.55 the path difference on the axis is 0.0077 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
