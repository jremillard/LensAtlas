# Zoom lens, 9 elements, 5.07 to 17.39 mm, f/3.30 to 5.10

- lens: US7791817B2/example-2
- source: US7791817B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.39
- f_number: 3.30 to 5.10
- half_field_deg: 40.475 to 12.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Electronic image pickup apparatus". It has 9
elements and 5 aspheric surfaces. The focal length is 5.07 to 17.39 mm at f/3.30 to 5.10, with a
half field of 40.475 to 12.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.30 | 40.475 | 16.56 | 3.25 | 3.91 |
| 2 | 9.58 | 4.50 | 22.01 | 8.92 | 2.93 | 11.86 |
| 3 | 17.39 | 5.10 | 12.22 | 1.97 | 16.23 | 5.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.232 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 6.345 | 3.08 | air | asphere |
| 3 | infinity | 7.8 | 1.83481 / 42.71 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | -1122.538 | 0.66 | 1.497 / 81.54 | element 2 |
| 6 | 10.192 | 1.7 | 1.90366 / 31.31 | element 3 |
| 7 | 29.093 | d7 | air |  |
| 8 | infinity | 0.75 | air | stop |
| 9 | 11.448 | 3.19 | 1.59201 / 67.02 | element 4, asphere |
| 10 | -14.103 | 0.1 | air | asphere |
| 11 | 7.659 | 2 | 1.72916 / 54.68 | element 5 |
| 12 | -47.547 | 0.1 | air |  |
| 13 | -288.469 | 1.51 | 1.883 / 40.76 | element 6 |
| 14 | -10.239 | 0.66 | 1.90366 / 31.31 | element 7 |
| 15 | 4.484 | d15 | air |  |
| 16 | 36.59 | 0.7 | 1.804 / 46.57 | element 8 |
| 17 | 14.378 | d17 | air |  |
| 18 | 10.143 | 3.55 | 1.58913 / 61.25 | element 9, asphere |
| 19 | -13.943 | 0.5 | air | asphere |
| 20 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.65289E-04 | -4.88389E-06 | -2.3291E-08 | 8.96908E-10 | -1.50387E-10 |
| 9 | 0 | -2.97053E-04 | -1.26024E-05 | 6.30126E-07 | -3.04937E-08 | 0 |
| 10 | 0 | 2.22265E-05 | -6.38515E-06 | 2.1512E-07 | -1.62773E-08 | 0 |
| 18 | 0 | -8.93052E-04 | 7.24554E-05 | -2.87069E-06 | 2.33783E-08 | 0 |
| 19 | 0 | -1.99543E-03 | 2.91865E-04 | -1.65663E-05 | 3.97965E-07 | -3.65767E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.58 | mm | 0.0383 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.39 | mm | 0.102 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 3: the table gives a focal length of 17.30 mm, 0.5 % below the printed 17.39.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
