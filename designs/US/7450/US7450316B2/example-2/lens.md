# Zoom lens, 10 elements, 5.09 to 43.95 mm, f/3.4 to 4.9

- lens: US7450316B2/example-2
- source: US7450316B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 43.95
- f_number: 3.4 to 4.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 10 elements and 6 aspheric surfaces. The focal length is 5.09 to 43.95 mm at
f/3.4 to 4.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.09 | 3.4 | not given | 0.7 | 16.19 | 3.53 | 4.908429 |
| 2 | 15.16 | 3.68 | not given | 8.82 | 7.42 | 12.57 | 3.553618 |
| 3 | 43.95 | 4.9 | not given | 17.15 | 0.6 | 19.5 | 3.988122 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.111 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.98 | 0.3 | air |  |
| 3 | 18.653 | 3.25 | 1.7725 / 49.6 | element 2 |
| 4 | -1327927.221 | d4 | air |  |
| 5 | -69.365 | 0.8 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.396 | 2.89 | air | asphere |
| 7 | -178.996 | 1.66 | 1.94595 / 17.98 | element 4 |
| 8 | -16.889 | 0.7 | 1.883 / 40.76 | element 5 |
| 9 | -46.559 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 6.275 | 2.58 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -15.213 | 0.1 | air | asphere |
| 13 | 5.541 | 1.69 | 1.603 / 65.44 | element 7 |
| 14 | 12.437 | 0.44 | 2.0033 / 28.27 | element 8 |
| 15 | 3.749 | d15 | air |  |
| 16 | 27.569 | 2.54 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -11.835 | 0.2 | air |  |
| 18 | -27.715 | 0.6 | 1.92286 / 20.88 | element 10 |
| 19 | 37777.911 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.81929E-04 | 3.70491E-05 | -6.86996E-07 | 4.56364E-09 |
| 6 | 0 | -7.91477E-04 | 2.05546E-05 | 5.63766E-07 | 1.45385E-08 |
| 9 | 0 | -2.53924E-04 | 6.21051E-06 | -4.27833E-07 | -5.16492E-12 |
| 11 | 0 | -7.73664E-04 | -8.31301E-07 | -4.22688E-07 | -1.20445E-07 |
| 12 | 0 | -9.77378E-09 | 8.78024E-10 | -9.31488E-07 | -7.08165E-08 |
| 16 | 0 | -2.46628E-04 | 1.04257E-05 | -4.43353E-07 | 6.07058E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.0204 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.16 | mm | 0.0606 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 43.95 | mm | 0.176 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
