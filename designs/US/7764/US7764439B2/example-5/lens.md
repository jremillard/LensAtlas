# Zoom lens, 9 elements, 6.6 to 31.91 mm, f/2.8 to 5.55

- lens: US7764439B2/example-5
- source: US7764439B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.6 to 31.91
- f_number: 2.8 to 5.55
- half_field_deg: 32.41 to 6.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.6 to 31.91 mm at
f/2.8 to 5.55, with a half field of 32.41 to 6.73 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.6 | 2.8 | 32.405 | 1.1 | 11.12 | 2.78 |
| 2 | 10.2 | 3.24 | 20.09 | 4.33 | 7.48 | 4.33 |
| 3 | 16.41 | 3.93 | 12.615 | 6.92 | 4.21 | 6.8 |
| 4 | 22.69 | 4.54 | 9.255 | 8.55 | 2.37 | 8.98 |
| 5 | 31.91 | 5.55 | 6.73 | 9.45 | 0.7 | 12.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.992 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 12.619 | 3.4 | 1.497 / 81.54 | element 2 |
| 3 | -117.88 | d3 | air |  |
| 4 | -15.197 | 1 | 1.8061 / 40.92 | element 3, asphere |
| 5 | 4.971 | 1.3 | air | asphere |
| 6 | 8.781 | 1.8 | 1.92286 / 20.88 | element 4 |
| 7 | 29.416 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 3.859 | 2.8 | 1.497 / 81.54 | element 5, asphere |
| 10 | -93.989 | 0.5 | 1.6727 / 32.1 | element 6 |
| 11 | 6.025 | 1.5 | 1.58913 / 61.14 | element 7 |
| 12 | -8.038 | 1.72 | air | asphere |
| 13 | -43.943 | 1 | 1.6935 / 53.21 | element 8, asphere |
| 14 | 5.308 | d14 | air | asphere |
| 15 | 489.427 | 1.8 | 1.48749 / 70.41 | element 9 |
| 16 | -9.935 | 1.5 | air |  |
| 17 | infinity | 0.53 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.064 | 1.94094E-05 | 1.16844E-05 | -3.83705E-07 | 4.75767E-09 |
| 5 | 0 | -8.11256E-04 | -8.10969E-06 | 3.79322E-07 | -7.17961E-08 |
| 9 | 0 | -1.00753E-03 | 4.09967E-08 | -4.44294E-06 | 9.40707E-08 |
| 12 | 0 | 4.6978E-03 | -4.89948E-06 | -1.77698E-05 | 4.35255E-06 |
| 13 | -2092.754 | -2.81666E-04 | -9.50198E-05 | -2.3597E-04 | 3.17349E-05 |
| 14 | 0 | 8.47602E-04 | -7.58376E-04 | -1.96245E-05 | 1.18487E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 16.41 | mm | 0.0656 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 22.69 | mm | 0.0908 | printed | lens table of Example 5 in text.md |
| f_5 | focal length | position 5 | 31.91 | mm | 0.128 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
