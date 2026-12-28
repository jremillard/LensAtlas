# Camera lens, 7 elements, 20 mm, f/1.21

- lens: US11567294B2/example-3
- source: US11567294B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 1.21
- half_field_deg: 20.5
- wavelength_um: 0.75
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 20 mm at f/1.21, with a half field of 20.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.75 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.853 | 2.9604 | 1.70504 / 53.34 | element 1, asphere |
| 2 | 39.9743 | 0.2367 | air | asphere |
| 3 | 11.9347 | 3.9228 | 1.8583 / 40.15 | element 2 |
| 4 | 278.6576 | 0.802 | 1.74591 / 25.96 | element 3 |
| 5 | 7.9457 | 2.2999 | air |  |
| 6 | infinity | 0.9238 | air | stop |
| 7 | -314.3973 | 0.7949 | 1.73995 / 26.96 | element 4 |
| 8 | 7.313 | 3.9317 | 1.8234 / 42.16 | element 5 |
| 9 | -83.5921 | 0.2357 | air |  |
| 10 | 31.4646 | 4.2352 | 1.89607 / 34.68 | element 6 |
| 11 | -97.4972 | 2.4179 | air |  |
| 12 | -17.5007 | 0.9429 | 1.57718 / 58.85 | element 7, asphere |
| 13 | infinity | 0.8261 | air | asphere |
| 14 | infinity | 4.354 | 1.48317 / 69.78 |  |
| 15 | infinity | 0.000975 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.43893419237E-19 | 2.12849975398E-04 | -8.16658492508E-05 | -3.5403222421E-06 | 5.05467163146E-06 | -1.01032273184E-07 | -1.66913940701E-07 |
| 2 | 0 | 0 | 2.97229517094E-04 | -9.31943300439E-05 | -1.28210385667E-05 | 7.69699855292E-06 | 3.64238695722E-07 | -3.43068562146E-07 |
| 12 | 0 | -9.5939421349E-20 | 6.07815592893E-04 | -8.42754899347E-04 | -2.5470371645E-04 | 1.72722869041E-04 | 3.44089292748E-05 | -1.82946244826E-05 |
| 13 | 0 | -4.10957120339E-19 | 3.19318449431E-04 | -6.59892094466E-04 | -1.7035013447E-04 | 1.25221669559E-04 | 2.04394894248E-05 | -1.35988060087E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.94688991501E-09 | 3.37381163171E-09 | -7.33642653974E-11 | -4.25516278153E-11 | 3.91047816736E-13 | 3.13358741738E-13 | -1.20149037735E-16 |
| 2 | -4.77229208804E-09 | 8.84783422262E-09 | 2.62815966372E-12 | -1.32015009338E-10 | 5.37311231559E-13 | 1.05892387792E-12 | -3.72423272797E-15 |
| 12 | -3.38715093603E-06 | 1.14915180683E-06 | 2.23736978045E-07 | -4.40938655253E-08 | -8.9829890737E-09 | 1.00743076039E-09 | 1.91837758272E-10 |
| 13 | -1.38858567448E-06 | 8.43780390507E-07 | 6.10692171735E-08 | -3.13611331241E-08 | -1.7244892868E-09 | 6.89432817292E-10 | 2.76803295001E-11 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | -1.04547295535E-15 | 0 | 0 |
| 2 | -3.53756579649E-15 | 0 | 0 |
| 12 | -1.24134358494E-11 | -1.64315906945E-12 | 6.18344266886E-14 |
| 13 | -8.25331029575E-12 | -1.8658363777E-13 | 4.13803920367E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.76 | mm | 0.015 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `bf` (calculated 4.36052): printed Bf is correct from the last (plano,
  aspheric) surface of the last lens; the calculation started one surface earlier and counted that
  lens as a plate.
