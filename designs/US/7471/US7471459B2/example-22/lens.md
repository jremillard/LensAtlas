# Zoom lens, 6 elements, 5.96 to 17.14 mm, f/3.41 to 5.79

- lens: US7471459B2/example-22
- source: US7471459B2
- example: Example 22, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 17.14
- f_number: 3.41 to 5.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.96 to 17.14 mm at
f/3.41 to 5.79. The table gives 3 positions.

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
| 1 | 5.96 | 3.41 | not given | 10.66 | 2.66 | 6.26 |
| 2 | 9.94 | 4.28 | not given | 4.78 | 3.12 | 9.13 |
| 3 | 17.14 | 5.79 | not given | 0.95 | 3.06 | 14.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.02 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.547 | 1.05 | air | asphere |
| 3 | 6.272 | 2.2 | 1.8081 / 22.76 | element 2 |
| 4 | 13.255 | d4 | air |  |
| 5 | infinity | -0.45 | air | stop |
| 6 | 3.721 | 1.4 | 1.7432 / 49.34 | element 3, asphere |
| 7 | -7358.609 | 0.5 | 1.68893 / 31.07 | element 4 |
| 8 | 3.002 | 1.19 | 1.51633 / 64.14 | element 5 |
| 9 | 6.657 | d9 | air | asphere |
| 10 | 11.922 | 1.1 | 1.52511 / 56.23 | element 6, asphere |
| 11 | 30423.657 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.273 | -4.57253E-05 | -8.76429E-06 | 2.14403E-08 | -2.20356E-08 |
| 6 | -0.978 | 2.62235E-03 | 5.71552E-05 | 1.38662E-05 | -7.2572E-08 |
| 9 | 0 | 7.42985E-03 | 6.754E-04 | 1.92625E-04 | 1.93182E-05 |
| 10 | 0 | 5.04258E-04 | 2.0983E-04 | 1.45376E-05 | 2.75747E-06 |
| 11 | 0 | 4.21538E-04 | 1.53746E-04 | 4.60241E-06 | 4.3543E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 22 in text.md |
| f_2 | focal length | position 2 | 9.94 | mm | 0.0398 | printed | lens table of Example 22 in text.md |
| f_3 | focal length | position 3 | 17.14 | mm | 0.0686 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
