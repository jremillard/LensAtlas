# Infrared zoom lens with an intermediate image, 9 elements, 6.677 to 1201.182 mm, f/2 to 5.84

- lens: US7012759B2/fig-73
- source: US7012759B2
- example: Tables for Figs. 73A to 73C in text.md
- type: infrared zoom lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 17
- object: infinity
- focal_length_mm: -1201.182 to -6.677
- f_number: 2 to 5.84
- wavelength_um: 10.0
- reading: AI

## Description

An infrared zoom lens by Panavision from the patent "Zoom lens system". It has a very large zoom
range, about 180 to 1: a first zoom part makes an intermediate image, and a second zoom part behind
it magnifies this image. It has 9 elements and 11 aspheric surfaces and one diffractive surface. The
table gives 17 positions. It works with heat radiation of 8 to 12 um, with lenses of germanium and
zinc selenide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 10 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d7 | d9 | d13 | d15 | d17 | d19 | d20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.677 | 2 | 5 | 239.848 | 72.916 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 2 | -7.583 | 2 | 25 | 216.543 | 76.22 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 3 | -9.331 | 2 | 55 | 180.384 | 82.379 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 4 | -11.805 | 2 | 85 | 143.845 | 88.919 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 5 | -14.069 | 2 | 105 | 119.259 | 93.504 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 6 | -23.805 | 2 | 155 | 58.715 | 104.048 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 7 | -48.419 | 2 | 205 | 16.543 | 96.221 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 8 | -84.275 | 2 | 231.305 | 30.757 | 55.701 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 9 | -133.455 | 2 | 243.545 | 72.218 | 2 | 276.674 | 5.03 | 29.517 | 5 | 74.251 |
| 10 | -175.637 | 2.3 | 243.545 | 72.218 | 2 | 248.444 | 42.18 | 22.953 | 2.644 | 74.251 |
| 11 | -231.172 | 2.9 | 243.545 | 72.218 | 2 | 220.313 | 79.972 | 12.626 | 3.31 | 74.251 |
| 12 | -304.215 | 3.4 | 243.545 | 72.218 | 2 | 187.659 | 109.931 | 5 | 13.631 | 74.251 |
| 13 | -400.368 | 3.5 | 243.545 | 72.218 | 2 | 146.432 | 114.831 | 10.137 | 44.821 | 74.251 |
| 14 | -526.915 | 3.8 | 243.545 | 72.218 | 2 | 112.38 | 95.642 | 19.763 | 88.436 | 74.251 |
| 15 | -693.449 | 4.6 | 243.545 | 72.218 | 2 | 97.552 | 67.311 | 26.212 | 125.146 | 74.251 |
| 16 | -912.675 | 5.3 | 243.545 | 72.218 | 2 | 94.304 | 40.305 | 25.615 | 155.997 | 74.251 |
| 17 | -1201.182 | 5.84 | 243.545 | 72.218 | 2 | 95.94 | 16.014 | 18.454 | 185.814 | 74.251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | air |  |
| 2 | 341.091 | 15 | 4.0032 | GERMANIUM, element 1, asphere |
| 3 | 442.256 | 14.496 | air | diffractive,  |
| 4 | 628.089 | 15 | 2.4065 | ZNSE, element 2 |
| 5 | 817.176 | d5 | air |  |
| 6 | 191.321 | 5 | 4.0032 | GERMANIUM, element 3, asphere |
| 7 | 101.374 | d7 | air |  |
| 8 | -108.986 | 5 | 4.0032 | GERMANIUM, element 4 |
| 9 | -133.542 | d9 | air |  |
| 10 | 132.195 | 10 | 4.0032 | GERMANIUM, element 5, asphere |
| 11 | 215.451 | 106.451 | air |  |
| 12 | 44.406 | 7 | 4.0032 | GERMANIUM, element 6, asphere |
| 13 | 47.364 | d13 | air | asphere |
| 14 | -146.583 | 5 | 4.0032 | GERMANIUM, element 7, asphere |
| 15 | -103.306 | d15 | air | asphere |
| 16 | -48.015 | 6 | 2.4065 | ZNSE, element 8, asphere |
| 17 | -54.69 | d17 | air | asphere |
| 18 | -134.51 | 5 | 4.0032 | GERMANIUM, element 9, asphere |
| 19 | -96.541 | d19 | air | asphere |
| 20 | infinity | d20 | air | stop, to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3170663 | 7.1675212E-10 | 4.6490286E-15 | 3.1509558E-20 | -3.0230207E-26 | 1.8711604E-43 | 7.2023035E-34 | -1.6899714E-38 |
| 6 | 0 | 8.8834511E-09 | -1.1017434E-12 | 4.2407818E-16 | -4.5843672E-20 | 0 | 0 | 0 |
| 10 | 0 | -4.146872E-08 | -1.1864804E-12 | 1.0375271E-16 | 1.4819552E-20 | 0 | 0 | 0 |
| 12 | 0.1424633 | -1.3741884E-08 | 2.0574529E-10 | 2.2356569E-13 | -9.2592205E-16 | 0 | 0 | 0 |
| 13 | 0.1341907 | 2.5853953E-07 | 6.3040925E-10 | -8.9182471E-13 | -2.1087914E-16 | 0 | 0 | 0 |
| 14 | 0 | -2.362723E-06 | -3.2069853E-09 | 1.9995538E-12 | -4.1873811E-15 | -4.5598387E-18 | 1.5355757E-21 | 2.7742963E-25 |
| 15 | 0 | -1.9992749E-06 | -2.7451965E-09 | 2.5915567E-12 | -5.4747396E-15 | 1.0432409E-18 | -9.7041838E-23 | 3.5844261E-25 |
| 16 | 0 | -5.5264489E-07 | -3.4855834E-11 | -1.5605019E-13 | 8.4346229E-16 | -2.6930213E-19 | 7.088685E-22 | -4.8763355E-25 |
| 17 | 0 | -1.9256081E-07 | 9.7560057E-12 | -3.1406997E-13 | 4.6996712E-16 | 4.3471337E-19 | -3.7957715E-22 | -2.4875152E-26 |
| 18 | 0 | 4.5197079E-07 | -4.7688707E-10 | -2.2771179E-13 | -7.3812375E-16 | 6.162105E-19 | -2.978292E-23 | -2.8295343E-26 |
| 19 | 0 | 3.906675E-07 | -2.676871E-10 | -3.7378469E-13 | -4.0450877E-16 | 3.9230103E-19 | -3.7514135E-23 | -8.0738327E-27 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.3668597E-05 | -2.0033872E-11 | -8.7007405E-16 | 1.3398245E-20 | 2.1922089E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -6.677 | mm | 0.0267 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_2 | focal length | position 2 | -7.583 | mm | 0.0303 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_3 | focal length | position 3 | -9.331 | mm | 0.0373 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_4 | focal length | position 4 | -11.805 | mm | 0.0472 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_5 | focal length | position 5 | -14.069 | mm | 0.0563 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_6 | focal length | position 6 | -23.805 | mm | 0.0952 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_7 | focal length | position 7 | -48.419 | mm | 0.194 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_7 | paraxial focus from the last surface | position 7 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_8 | focal length | position 8 | -84.275 | mm | 0.337 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_8 | paraxial focus from the last surface | position 8 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_9 | focal length | position 9 | -133.455 | mm | 0.534 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_9 | paraxial focus from the last surface | position 9 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_10 | focal length | position 10 | -175.637 | mm | 0.703 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_10 | paraxial focus from the last surface | position 10 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_11 | focal length | position 11 | -231.172 | mm | 0.925 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_11 | paraxial focus from the last surface | position 11 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_12 | focal length | position 12 | -304.215 | mm | 1.22 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_12 | paraxial focus from the last surface | position 12 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_13 | focal length | position 13 | -400.368 | mm | 1.6 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_13 | paraxial focus from the last surface | position 13 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_14 | focal length | position 14 | -526.915 | mm | 2.11 | printed | Tables for Figs. 73A to 73C in text.md |
| bf_14 | paraxial focus from the last surface | position 14 | 74.251 | mm | 0.3 | printed | Tables for Figs. 73A to 73C in text.md |
| f_15 | focal length | position 15 | -693.449 | mm | 2.77 | printed | Tables for Figs. 73A to 73C in text.md |
| f_16 | focal length | position 16 | -912.675 | mm | 3.65 | printed | Tables for Figs. 73A to 73C in text.md |
| f_17 | focal length | position 17 | -1201.182 | mm | 4.8 | printed | Tables for Figs. 73A to 73C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens makes an intermediate image and images it again, so the last image is upright and the
  focal length is negative. The patent prints the focal lengths without the sign.
- The table gives the names of the materials only. The indices are those of germanium and zinc
  selenide at 10 um, from the usual literature: 4.0032 and 2.4065. With them all 17 focal lengths
  fit within 0.06 %.
- The added phase of the diffractive surface 3 is printed in radians, as A1 p^2 + A2 p^4 and so on,
  with p in mm. C2, C4 and so on are these numbers times the wavelength (10 um) divided by 2 pi.
  Without the diffractive surface the long focal lengths are far off, with it they fit; so the unit
  and the sign are right.
- The image plane is the printed one. The paraxial focus is behind it (positive) or in front of it
  by 0.65 mm at position 15, 0.97 mm at position 16, 1.48 mm at position 17.
- The table was read by an AI from the text of the patent and traced before it was taken.
