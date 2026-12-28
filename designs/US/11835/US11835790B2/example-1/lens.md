# Camera lens, 19 elements, 34 mm, f/1.23

- lens: US11835790B2/example-1
- source: US11835790B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.23
- half_field_deg: 32.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 19 elements and 4 aspheric surfaces. The focal length is 34 mm at f/1.23,
with a half field of 32.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -291.138 | 2.5 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 28.268 | 8.06 | air | asphere |
| 3 | 166.122 | 4.37 | 1.883 / 40.8 | element 2 |
| 4 | -205.77 | 6.06 | air |  |
| 5 | -40.823 | 2.2 | 1.57501 / 41.5 | element 3 |
| 6 | 105.778 | 16.34 | 1.883 / 40.8 | element 4 |
| 7 | -55.541 | 1.62 | air |  |
| 8 | -41.251 | 2.5 | 1.69895 / 30.1 | element 5 |
| 9 | -227.662 | 0.2 | air |  |
| 10 | 80.371 | 7.02 | 1.83481 / 42.7 | element 6 |
| 11 | -123.358 | 10.77 | air |  |
| 12 | 106.282 | 5.82 | 1.91082 / 35.3 | element 7 |
| 13 | -98.258 | 0.2 | air |  |
| 14 | -135.08 | 6.45 | 1.53775 / 74.7 | element 8 |
| 15 | -35.249 | 1.8 | 1.66565 / 35.6 | element 9 |
| 16 | 333.514 | 2.04 | air |  |
| 17 | infinity | 4.03 | air | stop |
| 18 | -58.404 | 1.2 | 1.66565 / 35.6 | element 10 |
| 19 | 20.739 | 1 | 1.60401 / 20.8 | element 11 |
| 20 | 21.666 | 12.82 | 1.59522 / 67.7 | element 12 |
| 21 | -60.626 | 1.38 | air |  |
| 22 | -41.075 | 1.5 | 1.66565 / 35.6 | element 13 |
| 23 | -114.441 | 0.2 | air |  |
| 24 | 53.695 | 7.43 | 1.91082 / 35.3 | element 14 |
| 25 | -62.165 | 0.2 | air |  |
| 26 | -491.244 | 5.36 | 1.53775 / 74.7 | element 15 |
| 27 | -39.325 | 1.5 | 1.66565 / 35.6 | element 16 |
| 28 | 121.753 | 2.08 | air |  |
| 29 | -201.558 | 1.5 | 1.66565 / 35.6 | element 17 |
| 30 | 38.683 | 3.7 | 1.91082 / 35.3 | element 18 |
| 31 | 67.666 | 1.94 | air |  |
| 32 | 72.504 | 3.84 | 1.854 / 40.4 | element 19, asphere |
| 33 | -240.907 | 18.33 | air | asphere |
| 34 | infinity | 1.3 | 1.559 / 60 |  |
| 35 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.93985E-06 | -5.90058E-10 | 1.37812E-12 | 0 |
| 2 | 0 | -3.17484E-06 | -4.46107E-09 | 6.68835E-13 | 0 |
| 32 | 0 | -7.62588E-06 | -1.0485E-08 | -1.12851E-10 | 3.25087E-13 |
| 33 | 0 | 2.00325E-06 | -8.08877E-09 | -1.03389E-10 | 3.22321E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.82 | mm | 0.0793 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
