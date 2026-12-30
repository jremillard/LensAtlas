# Zoom lens, 12 elements, 3.41 to 32.69 mm, f/1.85 to 1.93

- lens: US7692862B2/table-7
- source: US7692862B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.41 to 32.69
- f_number: 1.85 to 1.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens capable of image stabilization and
imaging apparatus". It has 12 elements and 4 aspheric surfaces. The focal length is 3.41 to 32.69 mm
at f/1.85 to 1.93. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 3.41 | 1.85 | 0.7 | 17.57 | 5.35 | 3.05 | 0.99714 |
| 2 | 10.56 | 2.04 | 10.22 | 8.05 | 3.35 | 5.04 | 1.00382 |
| 3 | 32.69 | 1.93 | 16.05 | 2.22 | 4.43 | 3.97 | 1.00061 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.315 | 1.15 | 1.84660 / 23.9 | element 1 |
| 2 | 22.793 | 5.13 | 1.62041 / 60.3 | element 2 |
| 3 | -152.801 | 0.1 | air |  |
| 4 | 20.424 | 3.36 | 1.77250 / 49.6 | element 3 |
| 5 | 61.961 | d5 | air |  |
| 6 | 110.377 | 0.62 | 1.88299 / 40.7 | element 4 |
| 7 | 5.934 | 2.74 | air |  |
| 8 | -10.100 | 0.61 | 1.72915 / 54.7 | element 5 |
| 9 | 6.679 | 2.51 | 1.84660 / 23.9 | element 6 |
| 10 | -63.803 | d10 | air |  |
| 11 | infinity | 1.18 | air | stop |
| 12 | 149.998 | 1.49 | 1.58144 / 40.7 | element 7 |
| 13 | -22.495 | 1.05 | air |  |
| 14 | -20.030 | 1.1 | 1.80348 / 40.4 | element 8, asphere |
| 15 | -352.269 | 1.15 | air |  |
| 16 | 7.864 | 1.28 | 1.51007 / 56.2 | element 9, asphere |
| 17 | 12.061 | d17 | air |  |
| 18 | 29.219 | 0.64 | 1.84660 / 23.9 | element 10 |
| 19 | 10.420 | 2.43 | 1.48749 / 70.4 | element 11 |
| 20 | -67.150 | 0.1 | air |  |
| 21 | 14.339 | 3.24 | 1.51537 / 61.2 | element 12, asphere |
| 22 | -11.170 | d22 | air | asphere |
| 23 | infinity | 14.95 | 1.51680 / 64.2 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -3.63468 | -1.29991E-04 | 6.49179E-05 | -3.6747E-05 | 3.27856E-07 | 1.83619E-06 | 2.28542E-08 | -1.33223E-07 | 1.68989E-08 | 0 | 0 |
| 16 | -0.85994 | 0 | -2.04379E-05 | 0 | -1.33423E-06 | 0 | -4.35212E-08 | 0 | 2.0577E-09 | 0 | 0 |
| 21 | -6.22345 | 5.70608E-05 | -1.40452E-05 | -3.23014E-06 | -5.06969E-07 | -8.89029E-08 | -1.75413E-08 | -3.30966E-09 | -5.16958E-10 | -4.78013E-11 | 6.7501E-12 |
| 22 | 0.16193 | 4.71528E-05 | 1.66753E-05 | 2.1073E-06 | 3.41779E-08 | -4.0418E-08 | -1.15887E-08 | -2.34293E-09 | -4.18153E-10 | -7.05599E-11 | -1.14688E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.56 | mm | 0.0422 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 32.69 | mm | 0.131 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 0.7 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
