# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 4

- lens: US6104544A/embodiment-4
- source: US6104544A
- example: Table 7, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.55
- wavelength_um: 0.248
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Exposure apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, the wavelength of the lens.

## System

- Object at a distance of 104.71662 from surface 1.
- Stop: surface 36.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 955.26796 | 23 | 1.50839 |  |
| 2 | -675.53148 | 20.81278 | air |  |
| 3 | 788.04209 | 24 | 1.50839 |  |
| 4 | -320.7787 | 7.92536 | air |  |
| 5 | -261.99847 | 20 | 1.50839 |  |
| 6 | -613.40707 | 1.0475 | air |  |
| 7 | 343.77433 | 27 | 1.50839 |  |
| 8 | -614.74297 | 0.97572 | air |  |
| 9 | 220.40014 | 24 | 1.50839 |  |
| 10 | 111.87626 | 27.04713 | air |  |
| 11 | 230 | 23 | 1.50839 |  |
| 12 | -410 | 1.10686 | air |  |
| 13 | -2449.05 | 17 | 1.50839 |  |
| 14 | 118.87129 | 18.767 | air |  |
| 15 | -632.77988 | 12.9 | 1.50839 |  |
| 16 | 143.15226 | 26.88549 | air |  |
| 17 | -108.88557 | 15 | 1.50839 |  |
| 18 | 595.224 | 52.22565 | air |  |
| 19 | 1526.21 | 35 | 1.50839 |  |
| 20 | -168.52598 | 14.91509 | air |  |
| 21 | -120.87196 | 22.8 | 1.50839 |  |
| 22 | -188.10351 | 2.79782 | air |  |
| 23 | -3191.22 | 27 | 1.50839 |  |
| 24 | -296.62706 | 2.87255 | air |  |
| 25 | 697.45117 | 28 | 1.50839 |  |
| 26 | -669.27158 | 2.4978 | air |  |
| 27 | 358.82454 | 27 | 1.50839 |  |
| 28 | -2986.21 | 1.64701 | air |  |
| 29 | 223.50971 | 31 | 1.50839 |  |
| 30 | -1510.16 | 8.60527 | air |  |
| 31 | -3596.81 | 21 | 1.50839 |  |
| 32 | 141.11696 | 9.7689 | air |  |
| 33 | 194.353 | 17 | 1.50839 |  |
| 34 | 157.66411 | 31.54706 | air |  |
| 35 | -209.96142 | 15.9 | 1.50839 |  |
| 36 | 307.10883 | 56.68624 | air | stop |
| 37 | -175.13115 | 18 | 1.50839 |  |
| 38 | -1162.95 | 6.28784 | air |  |
| 39 | -505.38166 | 23 | 1.50839 |  |
| 40 | -213.39177 | 1.14438 | air |  |
| 41 | 3114.45 | 23 | 1.50839 |  |
| 42 | -339.03822 | 2.92283 | air |  |
| 43 | 460.54759 | 40 | 1.50839 |  |
| 44 | -326.27369 | 9.43498 | air |  |
| 45 | -231.89968 | 27 | 1.50839 |  |
| 46 | -372.57441 | 1.10071 | air |  |
| 47 | 390.03678 | 28 | 1.50839 |  |
| 48 | -1994.66 | 4.83032 | air |  |
| 49 | 182.18377 | 29 | 1.50839 |  |
| 50 | 525.45378 | 3.29194 | air |  |
| 51 | 138.6773 | 39.9 | 1.50839 |  |
| 52 | 312.43609 | 9.82671 | air |  |
| 53 | 511.48346 | 23 | 1.50839 |  |
| 54 | 81.45867 | 7.04896 | air |  |
| 55 | 93.64185 | 34 | 1.50839 |  |
| 56 | 934.3456 | 2 | air |  |
| 57 | 826.70065 | 35 | 1.50839 |  |
| 58 | 1680.21 | 28.7632 | air |  |

The number in the material column is the index at 248 nm.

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
- Stop: the text puts it in the air gap after surface 36. A chief ray that is parallel to the axis
  at the image meets the axis there.
- With NA 0.55 the path difference on the axis is 0.011 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
