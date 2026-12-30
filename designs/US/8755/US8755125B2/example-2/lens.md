# Zoom lens, 8 elements, 14.3 to 41.17 mm, f/3.63 to 5.71

- lens: US8755125B2/example-2
- source: US8755125B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.3 to 41.17
- f_number: 3.63 to 5.71
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens unit and imaging apparatus
incorporating the same". It has 8 elements and 6 aspheric surfaces. The focal length is 14.3 to
41.17 mm at f/3.63 to 5.71. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 14.3 | 3.63 | not given | 27.84 | 1.44 | 10.18 |
| 2 | 24.07 | 4.5 | not given | 12.16 | 2.32 | 20.26 |
| 3 | 41.17 | 5.71 | not given | 2.44 | 4.07 | 36.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.954 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 11.588 | 4.36 | air |  |
| 3 | 40.602 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 20.867 | 2.08 | air | asphere |
| 5 | 27.008 | 2.08 | 1.84666 / 23.78 | element 3 |
| 6 | 80.482 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 15.653 | 4.27 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -42.316 | 2.09 | air | asphere |
| 10 | 77.079 | 1.62 | 1.80518 / 25.43 | element 5 |
| 11 | 17.333 | 1.26 | air |  |
| 12 | 285.41 | 3.22 | 1.497 / 81.54 | element 6 |
| 13 | -14.417 | d13 | air |  |
| 14 | 68.546 | 1.2 | 1.62041 / 60.29 | element 7 |
| 15 | 25.465 | d15 | air |  |
| 16 | -41.615 | 2.36 | 1.52542 / 55.78 | element 8, asphere |
| 17 | -28.114 | 16.63 | air | asphere |
| 18 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.4 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -5.34419E-05 | 6.50544E-07 | -4.66175E-09 |
| 4 | 0 | -1.13249E-04 | 5.55538E-07 | -6.99697E-09 |
| 8 | 0 | -2.92183E-05 | -8.55319E-08 | -6.12894E-09 |
| 9 | 0 | 7.20769E-05 | -1.74406E-07 | -6.21813E-09 |
| 16 | 0 | 7.99281E-07 | 2.8399E-07 | 3.49115E-10 |
| 17 | 0 | 9.57808E-06 | 2.4807E-07 | 5.47588E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3 | mm | 0.0572 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 24.07 | mm | 0.0963 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 41.17 | mm | 0.165 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
