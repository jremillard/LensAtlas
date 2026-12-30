# Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 3

- lens: US6104544A/embodiment-3
- source: US6104544A
- example: Table 5, in text.md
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

- Object at a distance of 104.69561 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.11.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1364.36 | 23 | 1.50839 |  |
| 2 | -612.17411 | 20.81278 | air |  |
| 3 | 699.63988 | 24 | 1.50839 |  |
| 4 | -301.81026 | 7.92536 | air |  |
| 5 | -248.0015 | 20 | 1.50839 |  |
| 6 | -614.52792 | 1.0475 | air |  |
| 7 | 332.05244 | 27 | 1.50839 |  |
| 8 | -582.52759 | 0.97572 | air |  |
| 9 | 232.12759 | 24 | 1.50839 |  |
| 10 | 110.33434 | 27.04713 | air |  |
| 11 | 230.7959 | 23 | 1.50839 |  |
| 12 | -359.85171 | 1.10686 | air |  |
| 13 | -1275.75999 | 17 | 1.50839 |  |
| 14 | 127.98361 | 18.767 | air |  |
| 15 | -569.83204 | 12.9 | 1.50839 |  |
| 16 | 140.20359 | 26.88549 | air |  |
| 17 | -108.7677 | 15 | 1.50839 |  |
| 18 | 593.61218 | 51.86789 | air |  |
| 19 | 2324.85999 | 35 | 1.50839 |  |
| 20 | -163.53564 | 14.91509 | air |  |
| 21 | -121.26603 | 22.8 | 1.50839 |  |
| 22 | -192.12364 | 2.79782 | air |  |
| 23 | -4480.40997 | 27 | 1.50839 |  |
| 24 | -297.83388 | 2.87255 | air |  |
| 25 | 445.50685 | 28 | 1.50839 |  |
| 26 | -877.28296 | 2.4978 | air |  |
| 27 | 422.96766 | 27 | 1.50839 |  |
| 28 | -1570.03 | 1.64701 | air |  |
| 29 | 230.95785 | 31 | 1.50839 |  |
| 30 | 3000 | 8.60527 | air |  |
| 31 | 1800 | 21 | 1.50839 |  |
| 32 | 138.38357 | 9.7689 | air |  |
| 33 | 191.56081 | 17 | 1.50839 |  |
| 34 | 157.70119 | 31.54706 | air |  |
| 35 | -217.22866 | 15.9 | 1.50839 |  |
| 36 | 294.71194 | 41.93 | air |  |
| 37 | infinity | 14.76427 | air | stop |
| 38 | -173.19975 | 18 | 1.50839 |  |
| 39 | -973.64548 | 6.28784 | air |  |
| 40 | -467.87775 | 23 | 1.50839 |  |
| 41 | -215.12034 | 1.14438 | air |  |
| 42 | 2688.16 | 23 | 1.50839 |  |
| 43 | -320.4501 | 2.92283 | air |  |
| 44 | 441.22198 | 40 | 1.50839 |  |
| 45 | -347.09282 | 9.43495 | air |  |
| 46 | -239.46132 | 27 | 1.50839 |  |
| 47 | -386.98159 | 1.10071 | air |  |
| 48 | 381.41679 | 28 | 1.50839 |  |
| 49 | -2576.25 | 4.83032 | air |  |
| 50 | 186.44642 | 29 | 1.50839 |  |
| 51 | 570.80649 | 3.29194 | air |  |
| 52 | 138.75412 | 39.9 | 1.50839 |  |
| 53 | 316.2644 | 9.82671 | air |  |
| 54 | 504.37073 | 23 | 1.50839 |  |
| 55 | 80.2677 | 7.04896 | air |  |
| 56 | 91.17058 | 71 | 1.50839 |  |
| 57 | 1553.61 | 29.13809 | air |  |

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
- Misprint: the radius of surface 1 is printed as -1364.36. 1364.36 is used. Only so do the rays
  meet in one point.
- Field: the image field has a diameter of 31.2 mm.
- Stop: the text puts it in the air gap after surface 36, without a distance. The table here has it
  41.93 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With this correction the path difference on the axis at NA 0.55 is 0.015 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
