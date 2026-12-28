# Zoom lens, 18 elements, 10.3 to 145.499 mm, f/4.12 to 5.77

- lens: US10234663B2/example-3
- source: US10234663B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 145.499
- f_number: 4.12 to 5.77
- half_field_deg: 39.66 to 3.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable power optical system, optical device, and
method of manufacturing variable power optical system". It has 18 elements and 4 aspheric surfaces.
The focal length is 10.3 to 145.499 mm at f/4.12 to 5.77, with a half field of 39.66 to 3.01
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.12 | 39.6554 | 2.1 | 22.21167 | 3.2133 | 4.08103 | 1.60536 | 13.949266 |
| 2 | 59.49997 | 5.76 | 7.348 | 32.00138 | 6.1934 | 4.23594 | 3.05839 | 23.96409 | 15.183683 |
| 3 | 145.49942 | 5.77 | 3.0114 | 41.35684 | 2.2 | 1.8 | 5.49433 | 31.36057 | 14.947989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.4788 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 42.8963 | 8.6176 | 1.49782 / 82.57 | element 2 |
| 3 | -200 | 0.1 | air |  |
| 4 | 41.6251 | 4.938 | 1.816 / 46.59 | element 3 |
| 5 | 230.0985 | d5 | air |  |
| 6 | 500 | 1 | 1.851348 / 40.1 | element 4, asphere |
| 7 | 9.5652 | 3.8048 | air |  |
| 8 | -36.8357 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 44.2906 | 0.352 | air |  |
| 10 | 18.6401 | 4.2703 | 1.80809 / 22.74 | element 6 |
| 11 | -12.0124 | 1 | 1.90265 / 35.72 | element 7 |
| 12 | 83.8674 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 23.0558 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 12.1495 | 3.4115 | 1.59319 / 67.9 | element 9 |
| 16 | -46.471 | d16 | air |  |
| 17 | 13.479 | 6.828 | 1.816 / 46.59 | element 10 |
| 18 | 22.4551 | 1 | 1.85026 / 32.35 | element 11 |
| 19 | 10.9985 | 2 | air |  |
| 20 | 19.0986 | 3.217 | 1.5168 / 63.88 | element 12 |
| 21 | -11.778 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -21.0372 | 1.5 | air |  |
| 23 | 689.8893 | 1 | 1.8061 / 40.73 | element 14, asphere |
| 24 | 15.3049 | 2.846 | air |  |
| 25 | 16.4239 | 5.9978 | 1.56732 / 42.58 | element 15 |
| 26 | -8 | 1 | 1.851348 / 40.1 | element 16 |
| 27 | -24.2284 | d27 | air | asphere |
| 28 | -40 | 1.6708 | 1.49782 / 82.57 | element 17 |
| 29 | -19.2635 | 1 | 1.83441 / 37.28 | element 18 |
| 30 | -24.2511 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 10 | 1.38428E-05 | 2.39881E-07 | -9.46864E-09 | 1.17699E-10 | -5.2401E-13 |
| 23 | 0 | -1.65484E-05 | 7.20023E-07 | -8.24637E-09 | 1.55522E-10 | 0 |
| 27 | 0 | -5.2752E-05 | 1.28445E-07 | -5.41725E-09 | 1.08848E-11 | 0 |
| 30 | 0 | 3.58303E-05 | -1.13073E-07 | 6.69333E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.94931 | mm | 0.0558 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6554 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 59.49997 | mm | 0.238 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.18421 | mm | 0.0607 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 145.49942 | mm | 0.582 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.94893 | mm | 0.0727 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
