# Lithography lens for 248 nm, NA 0.6, example 4

- lens: US5808814A/example-4
- source: US5808814A
- example: Example 4, in text.md
- type: lithography, lenses
- elements: 23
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

- Object at a distance of 114.25 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 734.3406 | 21.818 | 1.50839 |  |
| 2 | -340.2643 | 0.5 | air |  |
| 3 | 285.4038 | 22.862 | 1.50839 |  |
| 4 | -805.2878 | 0.562 | air |  |
| 5 | 200.3927 | 22.916 | 1.50839 |  |
| 6 | -5488.5929 | 2.017 | air |  |
| 7 | 175.9518 | 13.2 | 1.50839 |  |
| 8 | 89.3671 | 23.506 | air |  |
| 9 | -251.294 | 13.2 | 1.50839 |  |
| 10 | 117.6377 | 17.782 | air |  |
| 11 | -385.3813 | 13.2 | 1.50839 |  |
| 12 | 202.4207 | 45.924 | air |  |
| 13 | -91.0702 | 37.285 | 1.50839 |  |
| 14 | -127.3432 | 1.121 | air |  |
| 15 | -328.0513 | 21.515 | 1.50839 |  |
| 16 | -189.7883 | 0.5 | air |  |
| 17 | 586.248 | 32.616 | 1.50839 |  |
| 18 | -361.8688 | 0.5 | air |  |
| 19 | 245.8447 | 42.666 | 1.50839 |  |
| 20 | -473.1517 | 0.5 | air |  |
| 21 | 264.6374 | 23.142 | 1.50839 |  |
| 22 | 1048.3873 | 0.5 | air |  |
| 23 | 148.4737 | 29.015 | 1.50839 |  |
| 24 | 103.0984 | 32.942 | air |  |
| 25 | -206.3282 | 13.2 | 1.50839 |  |
| 26 | 123.7969 | 32.915 | air |  |
| 27 | -131.6399 | 21.033 | 1.50839 |  |
| 28 | 7701.8857 | 36.508 | air |  |
| 29 | infinity | 16.112 | air | stop |
| 30 | -464.5546 | 22.943 | 1.50839 |  |
| 31 | -196.3589 | 0.5 | air |  |
| 32 | 550.6776 | 31.3 | 1.50839 |  |
| 33 | -389.3637 | 0.5 | air |  |
| 34 | 267.449 | 35.966 | 1.50839 |  |
| 35 | -973.8704 | 16.994 | air |  |
| 36 | -249.5509 | 13.2 | 1.50839 |  |
| 37 | -422.7325 | 0.651 | air |  |
| 38 | 292.4468 | 39.221 | 1.50839 |  |
| 39 | -482.4755 | 0.5 | air |  |
| 40 | 142.3114 | 33.754 | 1.50839 |  |
| 41 | 562.9071 | 0.5 | air |  |
| 42 | 127.0463 | 21.871 | 1.50839 |  |
| 43 | 203.4267 | 12.627 | air |  |
| 44 | -1103.3518 | 49.378 | 1.50839 |  |
| 45 | 49.2801 | 10.479 | air |  |
| 46 | 47.7728 | 20.357 | 1.50839 |  |
| 47 | 657.3074 | 15.455 | air |  |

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
- The stop has a row of its own here, so the numbers behind it are one higher than in the patent.
- Field: 26.4 mm is the diameter on the wafer, printed for example 1. The height is half of it.
- With NA 0.6 the path difference on the axis is 0.15 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
