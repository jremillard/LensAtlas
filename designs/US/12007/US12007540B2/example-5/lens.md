# Zoom lens, 17 elements, 72.089 to 291.216 mm, f/4.11 to 5.76

- lens: US12007540B2/example-5
- source: US12007540B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.089 to 291.216
- f_number: 4.11 to 5.76
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 2 aspheric surfaces. The focal length is 72.089 to 291.216 mm at f/4.11 to 5.76, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.089 | 4.11 | 10.8 | 1.999 | 16.215 | 14.635 | 2.46 | 2.587 |
| 2 | 127.828 | 5.08 | 6.2 | 19.042 | 4.357 | 8.753 | 8.342 | 13.994 |
| 3 | 291.216 | 5.76 | 2.8 | 67.176 | 1.434 | 15.415 | 1.68 | 33.312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.71535 | 2 | 1.72047 / 34.71 | element 1 |
| 2 | 80.30418 | 5.525 | 1.52841 / 76.45 | element 2 |
| 3 | 1732.34393 | 0.15 | air |  |
| 4 | 105.6071 | 4.367 | 1.52841 / 76.45 | element 3 |
| 5 | 1833.98806 | d5 | air |  |
| 6 | 50.96451 | 1 | 1.63854 / 55.38 | element 4 |
| 7 | 31.27733 | 5.703 | 1.54072 / 47.23 | element 5 |
| 8 | -116.40591 | 3.513 | air |  |
| 9 | -334.05327 | 1.01 | 1.72916 / 54.68 | element 6 |
| 10 | 14.6954 | 4.019 | 1.85025 / 30.05 | element 7 |
| 11 | 27.0835 | 4.02 | air |  |
| 12 | -30.2865 | 1 | 1.883 / 40.76 | element 8 |
| 13 | 242.48499 | d13 | air |  |
| 14 | 24.28616 | 6 | 1.4971 / 81.56 | element 9, asphere |
| 15 | -71.6563 | 0.15 | air | asphere |
| 16 | 44.41795 | 1 | 1.83481 / 42.74 | element 10 |
| 17 | 16.64892 | 6.828 | 1.497 / 81.54 | element 11 |
| 18 | -60.14473 | 2.55 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 27.55884 | 1 | 1.85025 / 30.05 | element 12 |
| 21 | 15.0296 | 5.101 | 1.744 / 44.79 | element 13 |
| 22 | -729.00902 | d22 | air |  |
| 23 | 36.86908 | 1 | 1.83481 / 42.74 | element 14 |
| 24 | 13.35164 | 1.811 | air |  |
| 25 | -97.63465 | 1 | 1.497 / 81.54 | element 15 |
| 26 | 10.77446 | 3.188 | 1.56732 / 42.82 | element 16 |
| 27 | 67.61985 | d27 | air |  |
| 28 | -53.76551 | 2.515 | 1.6398 / 34.47 | element 17 |
| 29 | -30.39235 | 34.157 | air |  |
| 30 | infinity | 2.85 | 1.54763 / 54.99 |  |
| 31 | infinity | 1.073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -3.8101959E-06 | -7.4330052E-07 | 4.7764585E-08 | 8.2871442E-09 | -7.127612E-10 | -2.2376391E-11 | 2.6543103E-12 |
| 15 | 0 | 1.2057187E-05 | -6.1289249E-07 | 9.5544449E-09 | 1.2023483E-08 | -7.8739197E-10 | -3.7131956E-11 | 3.4558207E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.089 | mm | 0.288 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 127.828 | mm | 0.511 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 291.216 | mm | 1.16 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
