# Lithography lens for 193 nm, NA 0.65, example 9

- lens: US6621555B1/example-9
- source: US6621555B1
- example: Numerical example 9, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Canon, from
the patent "Projection optical system and projection exposure apparatus with the same, and device
manufacturing method". 17 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 426.303 | 22.143 | 1.56020 | asphere |
| 2 | -293.27 | 44.991 | air | asphere |
| 3 | -239.063 | 12.287 | 1.56020 | asphere |
| 4 | 193.554 | 56.615 | air | asphere |
| 5 | 8175.282 | 27.396 | 1.56020 |  |
| 6 | -172.317 | 0.7 | air |  |
| 7 | 485.638 | 29.517 | 1.56020 |  |
| 8 | -226.633 | 62.198 | air |  |
| 9 | -543.539 | 11 | 1.56020 | asphere |
| 10 | 98.865 | 29.468 | air | asphere |
| 11 | -166.56 | 11 | 1.56020 |  |
| 12 | 579.649 | 35.061 | air |  |
| 13 | 804.055 | 34.406 | 1.56020 |  |
| 14 | -152.871 | 0.7 | air |  |
| 15 | 163.018 | 31.782 | 1.56020 |  |
| 16 | -1638.88 | 46.14 | air |  |
| 17 | -383.725 | 11 | 1.56020 |  |
| 18 | 151.783 | 30.642 | air |  |
| 19 | -147.895 | 15.264 | 1.56020 |  |
| 20 | 335.023 | 21.043 | air |  |
| 21 | 1046.74 | 35.362 | 1.56020 |  |
| 22 | -250.766 | 9.458 | air |  |
| 23 | 720.726 | 25.727 | 1.56020 |  |
| 24 | -397.727 | 94.567 | air |  |
| 25 | 980.555 | 34.089 | 1.56020 |  |
| 26 | -357.146 | 0.7 | air |  |
| 27 | 133 | 50.773 | 1.56020 |  |
| 28 | 386.552 | 0.918 | air |  |
| 29 | 107.997 | 41.164 | 1.56020 |  |
| 30 | 169.965 | 13.455 | air |  |
| 31 | 539.514 | 19.429 | 1.56020 |  |
| 32 | 106.461 | 0.7 | air |  |
| 33 | 92.023 | 41.003 | 1.56020 | asphere |
| 34 | 110.938 | 29.302 | air | asphere |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.17939E-07 | -2.481342E-12 | -8.514994E-16 | -5.507741E-21 | 4.244235E-23 | 1.894592E-27 | 0 |
| 2 | 0 | 1.984808E-09 | -2.379609E-12 | -1.277691E-15 | 2.269844E-19 | 2.746013E-23 | 6.870822E-28 | 0 |
| 3 | 0 | -6.127062E-08 | -2.439639E-11 | 4.940348E-15 | 1.783844E-19 | -3.758891E-23 | -1.387715E-26 | 0 |
| 4 | 0 | 1.351928E-07 | -2.155565E-11 | 4.979933E-15 | -2.254154E-20 | -1.550011E-22 | 1.237198E-26 | 0 |
| 9 | 0 | -1.029855E-08 | 4.222175E-13 | 9.252409E-16 | -3.320195E-20 | -2.287173E-23 | 1.356755E-27 | 0 |
| 10 | 0 | -1.647436E-08 | -6.863313E-12 | 2.498019E-16 | 3.078894E-21 | -4.351537E-23 | 6.281604E-28 | 0 |
| 33 | 0 | -7.87267E-08 | 3.170754E-12 | 7.552635E-16 | 1.26543E-18 | -3.54133E-22 | 7.175493E-26 | 0 |
| 34 | 0 | 5.393494E-07 | 1.483362E-10 | 4.549512E-14 | 5.826949E-17 | -4.706812E-20 | 3.185353E-23 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 20 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Image distance: not printed. It follows from the printed total length of 1000 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With NA 0.65 the path difference on the axis is 0.043 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
