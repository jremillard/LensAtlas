# Zoom lens, 9 elements, 3.41 to 9.71 mm, f/2.41 to 4.61

- lens: US9291799B2/example-3
- source: US9291799B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.41 to 9.71
- f_number: 2.41 to 4.61
- half_field_deg: 34.9 to 12.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 9 aspheric surfaces. The focal
length is 3.41 to 9.71 mm at f/2.41 to 4.61, with a half field of 34.9 to 12.71 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.41 | 2.41 | 34.895 | 7.22 | 1.84 | 1.3 |
| 2 | 5.75 | 3.41 | 21.17 | 4.09 | 1 | 5.27 |
| 3 | 9.71 | 4.61 | 12.715 | 0.75 | 2.5 | 7.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.4 | 1.72903 / 54.04 | element 1 |
| 2 | 3.324 | 1.15 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.19 | air |  |
| 5 | 8.808 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 12.906 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.399 | 1.43 | 1.62263 / 58.16 | element 3, asphere |
| 9 | -36.406 | 0.5 | air | asphere |
| 10 | 4.806 | 1.08 | 1.497 / 81.54 | element 4 |
| 11 | 26.975 | 0.4 | 2.001 / 29.13 | element 5 |
| 12 | 3.363 | 0.28 | air |  |
| 13 | 5.478 | 1.23 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -8.143 | d14 | air | asphere |
| 15 | -68.013 | 0.95 | 1.53367 / 55.82 | element 7 |
| 16 | -3.53 | 0.18 | air | asphere |
| 17 | -3.143 | 0.4 | 1.53367 / 55.82 | element 8, asphere |
| 18 | 7.849 | d18 | air |  |
| 19 | 8.435 | 1.15 | 1.63493 / 23.9 | element 9, asphere |
| 20 | -28.648 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.357 | -1.59618E-03 | -1.37159E-06 | -6.27652E-06 | 0 |
| 8 | -2.072 | 1.33346E-03 | -4.70405E-05 | -1.491E-05 | -8.27073E-08 |
| 9 | -2.838 | -7.25052E-04 | -4.8092E-06 | -1.63979E-05 | 9.31676E-08 |
| 13 | 0 | -1.91909E-03 | 2.0901E-04 | 0 | 0 |
| 14 | -0.152 | 1.25388E-04 | 1.66254E-04 | 0 | 0 |
| 16 | 0 | 4.34496E-03 | -9.93946E-04 | 0 | 0 |
| 17 | 0 | 5.26957E-03 | -1.00616E-03 | 0 | 0 |
| 19 | 0 | -1.31603E-03 | 1E-04 | 0 | 0 |
| 20 | 0 | 5E-04 | 1E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 5.75 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 9.71 | mm | 0.0388 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
