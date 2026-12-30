# Zoom lens, 6 elements, 5.53 to 16.036 mm, f/3.48 to 5.8

- lens: US7471459B2/example-11
- source: US7471459B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.53 to 16.036
- f_number: 3.48 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 6 aspheric surfaces. The focal length is 5.53 to 16.036 mm at
f/3.48 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.53 | 3.48 | not given | 12.2 | 2.5 | 4.47 |
| 2 | 10 | 4.49 | not given | 4.63 | 3.01 | 7.38 |
| 3 | 16.036 | 5.8 | not given | 0.95 | 2.5 | 12.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.493 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.015 | 1.36 | air | asphere |
| 3 | 6.467 | 1.8 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 13.95 | d4 | air |  |
| 5 | infinity | -0.45 | air | stop |
| 6 | 3.743 | 1.3 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 20.976 | 0.5 | 1.71736 / 29.52 | element 4 |
| 8 | 3.002 | 2.03 | 1.51633 / 64.14 | element 5 |
| 9 | 9.297 | d9 | air | asphere |
| 10 | 19.045 | 1 | 1.52511 / 56.23 | element 6, asphere |
| 11 | -241.584 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.788 | 5.88309E-04 | 1.25094E-05 | -6.84764E-08 | 1.92475E-09 |
| 3 | 0 | 2.80805E-10 | 7.99547E-07 | -3.58622E-12 | 0 |
| 6 | -1.016 | 2.19556E-03 | 9.52058E-05 | 2.20537E-06 | -7.19757E-08 |
| 9 | 0 | 6.49949E-03 | 6.51196E-04 | 8.1988E-05 | 1.62716E-05 |
| 10 | 0 | -8.1644E-11 | 4.00208E-05 | 1.51332E-05 | 2.94028E-06 |
| 11 | 0 | 7.72945E-07 | 5.03191E-05 | -1.14557E-05 | 4.64487E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.53 | mm | 0.0221 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 16.036 | mm | 0.0641 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
