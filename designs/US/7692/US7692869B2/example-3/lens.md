# Zoom lens, 13 elements, 6.96 to 69.46 mm, f/3.15 to 5.4

- lens: US7692869B2/example-3
- source: US7692869B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.96 to 69.46
- f_number: 3.15 to 5.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens unit". It has
13 elements and 5 aspheric surfaces. The focal length is 6.96 to 69.46 mm at f/3.15 to 5.4. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 6.96 | 3.15 | not given | 0.5 | 18.91 | 1.317 | 4.809 |
| 2 | 17.39 | 4.22 | not given | 8.317 | 8.997 | 11.825 | 4.215 |
| 3 | 69.46 | 5.4 | not given | 20.5 | 0.5 | 22.537 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.899 | 0.8 | 1.85186 / 25.38 | element 1 |
| 2 | 20.261 | 0.2 | air |  |
| 3 | 20.032 | 3.366 | 1.48814 / 70.76 | element 2 |
| 4 | 309.749 | 0.2 | air |  |
| 5 | 27.184 | 2.413 | 1.67536 / 48.54 | element 3 |
| 6 | 163.505 | d6 | air |  |
| 7 | 71.444 | 0.8 | 1.883 / 40.8 | element 4 |
| 8 | 6.787 | 4.32 | air | asphere |
| 9 | -9.209 | 0.7 | 1.71589 / 46.42 | element 5 |
| 10 | 27.21 | 0.327 | air |  |
| 11 | 24.549 | 1.771 | 1.82631 / 24.06 | element 6 |
| 12 | -18.473 | 0.1 | air |  |
| 13 | infinity | 4.25 | 1.84666 / 23.78 |  |
| 14 | infinity | 4.25 | 1.84666 / 23.78 |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 8.158 | 3.667 | 1.54801 / 44.78 | element 7, asphere |
| 18 | 47.265 | 2.653 | air |  |
| 19 | 8.903 | 3.561 | 1.4875 / 70.44 | element 8 |
| 20 | -7.424 | 1.548 | 1.84666 / 23.82 | element 9 |
| 21 | -3644.58 | 1.387 | air |  |
| 22 | -18.273 | 3.564 | 1.86658 / 41.2 | element 10 |
| 23 | 18.035 | 0.732 | air | asphere |
| 24 | 11.675 | 4 | 1.79183 / 24.51 | element 11 |
| 25 | -468.946 | d25 | air |  |
| 26 | 42.384 | 2.698 | 1.4875 / 70 | element 12, asphere |
| 27 | -11.471 | 0.47 | air | asphere |
| 28 | -11.287 | 2.682 | 1.85839 / 27.63 | element 13 |
| 29 | -20.905 | d29 | air |  |
| 30 | infinity | 1.357 | 1.516 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.49146E-04 | -8.87989E-07 | -5.13601E-08 |
| 17 | 0 | -3.15E-05 | -4.58569E-08 | 0 |
| 23 | 0 | 4.46785E-04 | 1.40889E-06 | 4.48084E-08 |
| 26 | 0 | 2.40604E-06 | -5.06963E-06 | 0 |
| 27 | 0 | 1.04466E-04 | -9.30455E-06 | 9.73798E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.96 | mm | 0.0278 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.39 | mm | 0.0696 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 69.46 | mm | 0.278 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.03 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.041 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.08 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
