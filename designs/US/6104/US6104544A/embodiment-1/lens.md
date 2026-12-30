# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 1

- lens: US6104544A/embodiment-1
- source: US6104544A
- example: Table 1, in text.md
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

- Object at a distance of 105.33208 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -821.9192 | 23 | 1.50839 |  |
| 2 | -391.93385 | 20.81278 | air |  |
| 3 | 334.30413 | 20 | 1.50839 |  |
| 4 | 239.01947 | 7.92536 | air |  |
| 5 | 267.66514 | 28 | 1.50839 |  |
| 6 | -618.41676 | 1.0475 | air |  |
| 7 | 337.90351 | 23 | 1.50839 |  |
| 8 | -1279.67 | 0.97572 | air |  |
| 9 | 200.03116 | 24 | 1.50839 |  |
| 10 | 105.22457 | 22.04713 | air |  |
| 11 | 219.65515 | 26 | 1.50839 |  |
| 12 | -546.12474 | 1.10686 | air |  |
| 13 | 4788.40002 | 17 | 1.50839 |  |
| 14 | 125.70412 | 20.767 | air |  |
| 15 | -381.5261 | 12.9 | 1.50839 |  |
| 16 | 134.364 | 26.88549 | air |  |
| 17 | -127.38724 | 15 | 1.50839 |  |
| 18 | 433.13808 | 52.33906 | air |  |
| 19 | 1260.83 | 35 | 1.50839 |  |
| 20 | -178.61526 | 14.91509 | air |  |
| 21 | -129.71674 | 22.8 | 1.50839 |  |
| 22 | -202.88016 | 2.79782 | air |  |
| 23 | -4128.12 | 27 | 1.50839 |  |
| 24 | -299.28737 | 2.87255 | air |  |
| 25 | 556.52963 | 28 | 1.50839 |  |
| 26 | -928.16848 | 2.4978 | air |  |
| 27 | 367.82207 | 30 | 1.50839 |  |
| 28 | -4438.51001 | 1.64701 | air |  |
| 29 | 220.29374 | 31 | 1.50839 |  |
| 30 | -1698.69 | 3.60527 | air |  |
| 31 | 4987.07001 | 21 | 1.50839 |  |
| 32 | 146.02635 | 11.7689 | air |  |
| 33 | 216.75649 | 17 | 1.50839 |  |
| 34 | 161.0129 | 31.54706 | air |  |
| 35 | -206.90673 | 15.9 | 1.50839 |  |
| 36 | 309.12541 | 42.08 | air |  |
| 37 | infinity | 14.01046 | air | stop |
| 38 | -183.11187 | 18 | 1.50839 |  |
| 39 | -894.1744 | 6.28784 | air |  |
| 40 | -409.02115 | 23 | 1.50839 |  |
| 41 | -215.49999 | 1.14438 | air |  |
| 42 | 3139.57999 | 23 | 1.50839 |  |
| 43 | -320.84882 | 2.92283 | air |  |
| 44 | 445.47649 | 38 | 1.50839 |  |
| 45 | -348.3738 | 11.43498 | air |  |
| 46 | -229.01731 | 27 | 1.50839 |  |
| 47 | -352.88961 | 1.10071 | air |  |
| 48 | 370.91242 | 25 | 1.50839 |  |
| 49 | -3446.41 | 4.83032 | air |  |
| 50 | 178.3545 | 32 | 1.50839 |  |
| 51 | 471.60399 | 3.29194 | air |  |
| 52 | 137.85195 | 39.9 | 1.50839 |  |
| 53 | 331.09797 | 9.82671 | air |  |
| 54 | 520.77561 | 23 | 1.50839 |  |
| 55 | 80.26937 | 7.04896 | air |  |
| 56 | 90.74309 | 71 | 1.50839 |  |
| 57 | 1836.49001 | 28.62263 | air |  |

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
  42.08 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.55 the path difference on the axis is 0.013 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
