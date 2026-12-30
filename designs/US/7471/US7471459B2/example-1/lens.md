# Zoom lens, 6 elements, 6.795 to 19.666 mm, f/3.43 to 5.81

- lens: US7471459B2/example-1
- source: US7471459B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.795 to 19.666
- f_number: 3.43 to 5.81
- half_field_deg: 30.39 to 10.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.795 to 19.666 mm
at f/3.43 to 5.81, with a half field of 30.39 to 10.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.795 | 3.43 | 30.395 | 14.53 | 1.97 | 5.8 |
| 2 | 11.618 | 4.34 | 17.94 | 6.17 | 2.41 | 8.08 |
| 3 | 19.666 | 5.81 | 10.705 | 1.12 | 3.21 | 11.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.789 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 5.837 | 1.71 | air |  |
| 3 | 13.554 | 1.47 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 75.183 | d4 | air | asphere |
| 5 | infinity | -0.72 | air | stop |
| 6 | 3.826 | 3 | 1.497 / 81.54 | element 3, asphere |
| 7 | -19.669 | 0.5 | 1.92286 / 18.9 | element 4 |
| 8 | -133.221 | 1.09 | 1.6935 / 53.21 | element 5 |
| 9 | -23.946 | d9 | air | asphere |
| 10 | -68.471 | 0.8 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 7.284 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.05 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.90406E-04 | -2.19067E-05 | 1.93834E-06 | -3.55926E-08 |
| 4 | 0 | -6.25636E-04 | -1.55735E-05 | 1.40541E-06 | -3.74784E-08 |
| 6 | 0 | -3.84634E-04 | -1.86499E-05 | 9.9723E-06 | -5.98509E-07 |
| 9 | 0 | 3.29823E-03 | 2.17032E-04 | -1.07505E-05 | 8.77866E-06 |
| 10 | 0 | 9.19324E-04 | -7.15668E-04 | 2.38646E-04 | -2.14848E-05 |
| 11 | 0 | 1.04459E-03 | -5.99256E-04 | 2.45269E-04 | -2.50329E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.795 | mm | 0.0272 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.618 | mm | 0.0465 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.666 | mm | 0.0787 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The half field is printed with Example 19, which is the same lens with one plane plate instead of
  two.
