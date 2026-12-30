# Zoom lens, 13 elements, 2.315 to 62.952 mm, f/1.89 to 3.54

- lens: US8441557B2/embodiment-2
- source: US8441557B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.315 to 62.952
- f_number: 1.89 to 3.54
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 13 elements
and 8 aspheric surfaces. The focal length is 2.315 to 62.952 mm at f/1.89 to 3.54. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 2.315 | 1.89 | not given | 0.957 | 21.743 | 6.194 | 3.767 |
| 2 | 12.072 | 2.31 | not given | 14.847 | 7.852 | 2.795 | 7.166 |
| 3 | 62.952 | 3.54 | not given | 21.871 | 0.828 | 7.959 | 2.003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.667 | 0.85 | 1.847 / 23.78 | element 1 |
| 2 | 39.659 | 4.329 | 1.593 / 68.62 | element 2 |
| 3 | -51.988 | 0.15 | air |  |
| 4 | 60.473 | 2.018 | 1.773 / 49.62 | element 3 |
| 5 | -136.857 | 0.15 | air |  |
| 6 | 24.67 | 1.845 | 1.911 | element 4 |
| 7 | 64.309 | d7 | air |  |
| 8 | -21.277 | 0.6 | 1.806 / 40.73 | element 5, asphere |
| 9 | 5.699 | 1.579 | air | asphere |
| 10 | -7.692 | 0.4 | 1.911 | element 6 |
| 11 | 14.028 | 0.267 | air |  |
| 12 | 13.993 | 1.348 | 1.946 / 17.98 | element 7 |
| 13 | -16.327 | d13 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | 10.133 | 2.336 | 1.801 / 45.45 | element 8, asphere |
| 16 | 22.082 | d16 | air | asphere |
| 17 | 10.212 | 1.8 | 1.583 / 59.46 | element 9, asphere |
| 18 | infinity | 0.676 | 1.847 / 23.78 | element 10 |
| 19 | 8.315 | 1.724 | 1.697 / 55.46 | element 11 |
| 20 | -15.187 | d20 | air |  |
| 21 | 18.269 | 0.451 | 1.851 / 40.1 | element 12, asphere |
| 22 | 5.02 | 1.922 | air | asphere |
| 23 | 5.637 | 2.464 | 1.553 / 71.68 | element 13 |
| 24 | -10.468 | 0.949 | air | asphere |
| 25 | infinity | 1.045 | 1.552 / 63.42 |  |
| 26 | infinity | 0.5 | 1.517 / 64.2 |  |
| 27 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.36E-03 | -2.59E-04 | 1.66E-05 | -3.92E-07 |
| 9 | 0 | 2.25E-03 | -2.14E-04 | 3.54E-06 | 1.04E-06 |
| 15 | 0 | 2.45E-04 | 1.39E-05 | 1.86E-07 | 2.59E-09 |
| 16 | 0 | 4.46E-04 | 2.65E-05 | 3.09E-07 | 1.96E-08 |
| 17 | 0 | -3.42E-04 | 9.04E-06 | -3.72E-07 | 7.49E-09 |
| 21 | 0 | -2.81E-03 | 8.96E-05 | 6.51E-05 | -6.44E-06 |
| 22 | 0 | -3.28E-03 | -1.65E-04 | 1.44E-04 | -1.34E-05 |
| 24 | 0 | 2.45E-03 | 1.23E-04 | -3E-05 | 1.73E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.315 | mm | 0.00926 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.072 | mm | 0.0483 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 62.952 | mm | 0.252 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
