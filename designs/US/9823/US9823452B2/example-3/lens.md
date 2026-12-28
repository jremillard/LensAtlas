# Zoom lens, 11 elements, 14.29 to 41.15 mm, f/2.9 to 4.9

- lens: US9823452B2/example-3
- source: US9823452B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.29 to 41.15
- f_number: 2.9 to 4.9
- half_field_deg: 40.67 to 15.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 14.29 to 41.15 mm at f/2.9 to
4.9, with a half field of 40.67 to 15.17 degrees. The table gives 3 positions.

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
| 1 | 14.29 | 2.9 | 40.67 | 6.54 | 11.76 | 6.96 | 1 |
| 2 | 23.37 | 3.6 | 25.925 | 8.06 | 4.77 | 6.13 | 9.21 |
| 3 | 41.15 | 4.9 | 15.17 | 5.11 | 1 | 4.74 | 24.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.37 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 12.744 | 5.6 | air |  |
| 3 | -251.781 | 1.5 | 1.55332 / 71.68 | element 2, asphere |
| 4 | 79.464 | 1 | air | asphere |
| 5 | 25.856 | 2.3 | 1.84666 / 23.78 | element 3 |
| 6 | 64.55 | d6 | air |  |
| 7 | -16.3 | 1.2 | 1.816 / 46.62 | element 4 |
| 8 | -32.54 | d8 | air |  |
| 9 | 19.73 | 3.33 | 1.72903 / 54.04 | element 5, asphere |
| 10 | -37.03 | 1 | air | asphere |
| 11 | infinity | 2.06 | air | stop |
| 12 | 36.606 | 4 | 1.497 / 81.54 | element 6 |
| 13 | -16.554 | 1.65 | 1.90366 / 31.32 | element 7 |
| 14 | -45.819 | 2.89 | air |  |
| 15 | 47.545 | 1.8 | 1.91082 / 35.25 | element 8 |
| 16 | 9.909 | 4.37 | 1.55332 / 71.68 | element 9 |
| 17 | -360.304 | d17 | air |  |
| 18 | 54.132 | 2.5 | 1.84666 / 23.78 | element 10 |
| 19 | -57.224 | 3.61 | air |  |
| 20 | -12.75 | 1.5 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -201.535 | d21 | air | asphere |
| 22 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.76209E-05 | -4.80755E-07 | 1.22796E-09 | 0 |
| 4 | 0 | 3.36897E-05 | -5.57368E-07 | 1.95323E-10 | 2.282E-12 |
| 9 | 0 | -2.29537E-05 | -5.48437E-08 | 3.3999E-10 | 0 |
| 10 | 0.225 | 1.45533E-05 | -9.37758E-08 | 4.0051E-10 | 0 |
| 20 | 0 | 1.11261E-04 | -9.24608E-07 | 8.11609E-09 | 0 |
| 21 | 0 | 6.21375E-05 | -9.20195E-07 | 3.7409E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.29 | mm | 0.0572 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.67 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 23.37 | mm | 0.0935 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 41.15 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
