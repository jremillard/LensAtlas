# Zoom lens, 9 elements, 14.26 to 41.16 mm, f/3.6 to 5.8

- lens: US9823452B2/example-10
- source: US9823452B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.26 to 41.16
- f_number: 3.6 to 5.8
- half_field_deg: 40.27 to 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 5 aspheric surfaces. The focal length is 14.26 to 41.16 mm at f/3.6 to
5.8, with a half field of 40.27 to 15.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 14.26 | 3.6 | 40.275 | 7.98 | 10.58 | 5.9 | 1.29 |
| 2 | 24.25 | 4.5 | 25.06 | 6.49 | 4.67 | 3.48 | 10.96 |
| 3 | 41.16 | 5.8 | 15.13 | 5.45 | 1 | 1.5 | 26.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.813 | 1.8 | 1.80139 / 45.45 | element 1 |
| 2 | 13.169 | 4.6 | air | asphere |
| 3 | 19.214 | 2.8 | 1.84666 / 23.78 | element 2 |
| 4 | 48.038 | d4 | air |  |
| 5 | -17.786 | 1.2 | 1.91082 / 35.25 | element 3 |
| 6 | -40.182 | d6 | air |  |
| 7 | 13.148 | 2.8 | 1.76802 / 49.24 | element 4, asphere |
| 8 | -34.628 | 1.3 | air | asphere |
| 9 | infinity | 3.93 | air | stop |
| 10 | 411.39 | 1 | 2.00069 / 25.46 | element 5 |
| 11 | 8.896 | 3.76 | 1.497 / 81.54 | element 6 |
| 12 | -14.095 | d12 | air |  |
| 13 | -39.406 | 1.5 | 1.68893 / 31.16 | element 7 |
| 14 | 44.612 | 3 | 1.95906 / 17.47 | element 8 |
| 15 | -37.129 | 3.76 | air |  |
| 16 | -11.595 | 1.5 | 1.59282 / 68.63 | element 9, asphere |
| 17 | -47.504 | d17 | air | asphere |
| 18 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.52816E-05 | -6.34338E-08 | -2.46277E-09 | 1.72457E-11 | -1.08367E-13 |
| 7 | 0 | -5.8101E-05 | 3.19578E-08 | 0 | 0 | 0 |
| 8 | 0.225 | 6.40243E-05 | -3.56726E-08 | 0 | 0 | 0 |
| 16 | 0 | 5.29931E-05 | 6.88364E-07 | -2.67817E-08 | 3.71008E-10 | 0 |
| 17 | 0 | 4.58918E-06 | -1.1176E-08 | -1.2447E-08 | 1.24055E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.26 | mm | 0.057 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.275 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
