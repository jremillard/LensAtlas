# Zoom lens, 11 elements, 14.28 to 41.16 mm, f/3.5 to 5.3

- lens: US9823452B2/example-4
- source: US9823452B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.16
- f_number: 3.5 to 5.3
- half_field_deg: 40.8 to 15.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 14.28 to 41.16 mm at f/3.5 to
5.3, with a half field of 40.8 to 15.13 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.5 | 40.8 | 8.14 | 14.03 | 7.51 | 1.3 |
| 2 | 24.26 | 4 | 25.015 | 7.37 | 5.67 | 6.41 | 9.75 |
| 3 | 41.16 | 5.3 | 15.13 | 6.19 | 1 | 4.44 | 24.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.337 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 12.85 | 5 | air |  |
| 3 | -251.781 | 1.5 | 1.55332 / 71.68 | element 2, asphere |
| 4 | 79.464 | 1 | air | asphere |
| 5 | 19.094 | 2.3 | 1.84666 / 23.78 | element 3 |
| 6 | 32.978 | d6 | air |  |
| 7 | -17.67 | 1.2 | 1.816 / 46.62 | element 4 |
| 8 | -28.232 | d8 | air |  |
| 9 | 19.73 | 2.99 | 1.72903 / 54.04 | element 5, asphere |
| 10 | -43.582 | 1 | air | asphere |
| 11 | infinity | 1.58 | air | stop |
| 12 | 33.023 | 4 | 1.497 / 81.54 | element 6 |
| 13 | -16.554 | 3.17 | 1.90366 / 31.32 | element 7 |
| 14 | -45.819 | 2.57 | air |  |
| 15 | 59.459 | 1.28 | 1.91082 / 35.25 | element 8 |
| 16 | 9.909 | 4.37 | 1.55332 / 71.68 | element 9 |
| 17 | -240.472 | d17 | air |  |
| 18 | 93.686 | 2.5 | 1.84666 / 23.78 | element 10 |
| 19 | -37.462 | 3.27 | air |  |
| 20 | -12.07 | 1.5 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -201.535 | d21 | air | asphere |
| 22 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.29554E-04 | -6.46568E-07 | 1.33383E-09 | 0 |
| 4 | 0 | 1.11794E-04 | -7.06399E-07 | 4.24412E-10 | -1.26386E-12 |
| 9 | 0 | -1.44277E-05 | -8.62921E-08 | 1.95201E-10 | 0 |
| 10 | 0.225 | 1.32966E-05 | -1.06036E-07 | 2.60465E-10 | 0 |
| 20 | 0 | 1.25647E-04 | -1.17364E-06 | 1.2415E-08 | 0 |
| 21 | 0 | 6.95078E-05 | -1.11626E-06 | 6.08212E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.26 | mm | 0.097 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
