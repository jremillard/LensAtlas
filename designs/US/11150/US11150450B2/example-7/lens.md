# Zoom lens, 18 elements, 19.052 to 268.951 mm, f/3.59 to 6.83

- lens: US11150450B2/example-7
- source: US11150450B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.052 to 268.951
- f_number: 3.59 to 6.83
- half_field_deg: 36.7 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, imaging optical device, and digital
device". It has 18 elements and 2 aspheric surfaces. The focal length is 19.052 to 268.951 mm at
f/3.59 to 6.83, with a half field of 36.7 to 3.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d28 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 19.052 | 3.587 | 36.698 | 1.768 | 31.841 | 1.576 | 7.356 | 2.088 | 35.034719 |
| 2 | 72.465 | 5.2 | 11.087 | 28.614 | 8.815 | 6.118 | 2.814 | 9.323 | 60.83838 |
| 3 | 268.951 | 6.834 | 3.022 | 69.445 | 2.626 | 6.588 | 2.343 | 1.986 | 92.377924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.334 | 1.576 | 1.84666 / 23.78 | element 1 |
| 2 | 58.713 | 8.749 | 1.48749 / 70.44 | element 2 |
| 3 | 1143.504 | 0.131 | air |  |
| 4 | 79.732 | 5.246 | 1.48749 / 70.44 | element 3 |
| 5 | 383.047 | d5 | air |  |
| 6 | 65.579 | 1.182 | 1.8042 / 46.5 | element 4 |
| 7 | 14.138 | 7.109 | air |  |
| 8 | -34.361 | 1.182 | 1.8042 / 46.5 | element 5 |
| 9 | 73.648 | 0.131 | air |  |
| 10 | 31.477 | 4.458 | 1.84666 / 23.78 | element 6 |
| 11 | -44.838 | 0.852 | air |  |
| 12 | -27.237 | 1.182 | 1.7725 / 49.62 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1.313 | air | stop |
| 15 | 22.141 | 3.287 | 1.618 / 63.39 | element 8 |
| 16 | 53.768 | 0.197 | 1.5138 / 52.97 | element 9 |
| 17 | 91.605 | 2.871 | air | asphere |
| 18 | 88.218 | 1.182 | 1.84666 / 23.78 | element 10 |
| 19 | 30.773 | 6.094 | 1.497 / 81.61 | element 11 |
| 20 | -26.232 | d20 | air |  |
| 21 | -120.734 | 1.182 | 1.7725 / 49.62 | element 12 |
| 22 | 15.355 | 4.001 | 1.68893 / 31.16 | element 13 |
| 23 | 56.639 | d23 | air | asphere |
| 24 | 132.608 | 3.481 | 1.58913 / 61.25 | element 14 |
| 25 | -32.196 | 1.231 | air |  |
| 26 | 27.037 | 5.698 | 1.54814 / 45.82 | element 15 |
| 27 | -25.78 | 1.313 | 1.92119 / 23.96 | element 16 |
| 28 | -260.537 | d28 | air |  |
| 29 | 296.776 | 1.973 | 1.84666 / 23.78 | element 17 |
| 30 | -72.803 | 1.182 | 1.7725 / 49.62 | element 18 |
| 31 | 35.286 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 23.627 | 3.4125E-05 | -1.0678E-08 | 4.3372E-10 | -3.4365E-12 | 7.5166E-15 |
| 23 | 0 | -8.0329E-06 | -6.8365E-09 | -1.4852E-10 | 7.2251E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.052 | mm | 0.0762 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.039 | mm | 0.14 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 72.465 | mm | 0.29 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 268.951 | mm | 1.08 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
