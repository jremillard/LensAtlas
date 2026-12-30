# Lithography lens for the i line (365 nm), NA 0.6

- lens: US5856884A/embodiment-3
- source: US5856884A
- example: Third embodiment, Table 3, in text.md
- type: lithography, lenses
- elements: 30
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.6
- wavelength_um: 0.36501
- reading: AI

## Description

A lens for wafer steppers and scanners, by Nikon, for the ultraviolet light of a mercury lamp. It
makes the picture of the reticle five times smaller. Six groups of lenses of several kinds of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365.01 nm, the wavelength of the patent.

## System

- Object at a distance of 80.00014 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.12.
- Field: image heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1200.16735 | 20 | 1.612624 |  |
| 2 | 252.41918 | 13.282155 | air |  |
| 3 | 1104.74961 | 27.351074 | 1.666366 |  |
| 4 | -365.57759 | 0.5 | air |  |
| 5 | 219.67445 | 32.940214 | 1.612624 |  |
| 6 | 5729.73719 | 0.5 | air |  |
| 7 | 388.77096 | 18 | 1.612624 |  |
| 8 | 181.66356 | 19.48965 | air |  |
| 9 | 1349.18106 | 18 | 1.612624 |  |
| 10 | -2044.04086 | 0.5 | air |  |
| 11 | 198.90454 | 37.815325 | 1.511828 |  |
| 12 | -459.97146 | 0.5 | air |  |
| 13 | infinity | 18 | 1.580134 |  |
| 14 | -650.00004 | 0.5 | air |  |
| 15 | 763.62731 | 20 | 1.627412 |  |
| 16 | 108.34527 | 22.926117 | air |  |
| 17 | -307.51712 | 20 | 1.666366 |  |
| 18 | 144.34559 | 26.633043 | air |  |
| 19 | -118.58168 | 21.210283 | 1.579185 |  |
| 20 | -8538.65481 | 9.508418 | air |  |
| 21 | -265.30059 | 20.866736 | 1.635997 |  |
| 22 | -165.62349 | 0.5 | air |  |
| 23 | -1067.67661 | 22.462453 | 1.627412 |  |
| 24 | -274.49428 | 0.5 | air |  |
| 25 | 538.06942 | 39.47286 | 1.627412 |  |
| 26 | -225.30578 | 0.5 | air |  |
| 27 | 258.18195 | 21.735702 | 1.627412 |  |
| 28 | 662.58366 | 0.5 | air |  |
| 29 | 132.6686 | 31.523872 | 1.579185 |  |
| 30 | 116.89581 | 20.763288 | air |  |
| 31 | 175.02197 | 18 | 1.666366 |  |
| 32 | 113.97791 | 24.863797 | air |  |
| 33 | -169.15711 | 20 | 1.535754 |  |
| 34 | 304.15087 | 27.260887 | air |  |
| 35 | -92.35728 | 20 | 1.635997 |  |
| 36 | -3073.10584 | 1.833528 | air |  |
| 37 | -1151.88372 | 32.916869 | 1.511828 |  |
| 38 | -132.10553 | 20.972258 | air |  |
| 39 | infinity | 22.125721 | air | stop |
| 40 | -2004.64763 | 26.235466 | 1.612624 |  |
| 41 | -288.59787 | 0.5 | air |  |
| 42 | 791.53026 | 29.409015 | 1.612624 |  |
| 43 | -500.61734 | 0.5 | air |  |
| 44 | 351.4834 | 36.742532 | 1.612624 |  |
| 45 | -617.89501 | 7.544922 | air |  |
| 46 | -347.22007 | 20 | 1.619287 |  |
| 47 | 651.25811 | 0.5 | air |  |
| 48 | 304.69319 | 36.348688 | 1.627412 |  |
| 49 | -803.84837 | 0.5 | air |  |
| 50 | 196.85399 | 28.530844 | 1.511828 |  |
| 51 | 561.63983 | 0.5 | air |  |
| 52 | 108.36027 | 38.621401 | 1.511828 |  |
| 53 | 410.94509 | 2.669656 | air |  |
| 54 | 631.41884 | 20 | 1.635997 |  |
| 55 | 67.6253 | 9.572511 | air |  |
| 56 | 105.06548 | 25.956009 | 1.511828 |  |
| 57 | -554.39834 | 4.262811 | air |  |
| 58 | -449.23764 | 19.592881 | 1.635997 |  |
| 59 | 79.87513 | 0.5 | air |  |
| 60 | 59.26629 | 21.558875 | 1.635997 |  |
| 61 | -2130.8675 | 15.49998 | air |  |

The number in the material column is the index at 365.01 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 15.49998 | mm | 0.062 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the lenses behind the surfaces 23, 25 and 27 have the index 1.511828 in the text. With
  1.627412, as at the same place in the fourth embodiment, image, magnification and path difference
  are right.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 31.2 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
