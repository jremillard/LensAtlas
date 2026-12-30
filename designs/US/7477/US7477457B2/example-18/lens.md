# Zoom lens, 8 elements, 5.06 to 24.29 mm, f/3.03 to 5.05

- lens: US7477457B2/example-18
- source: US7477457B2
- example: Example 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.03 to 5.05
- half_field_deg: 40.77 to 9.185
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.03 to 5.05, with a half field of 40.77 to 9.185 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.03 | 40.77 | 0.72 | 11.55 | 2.78 | 2.78 |
| 2 | 11.98 | 4.41 | 18.065 | 4.69 | 4.15 | 7.77 | 2.99 |
| 3 | 24.29 | 5.05 | 9.185 | 12.81 | 0.93 | 10.07 | 3.33 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.636 | 3.46 | 1.497 / 81.54 | element 1, asphere |
| 2 | 1651.373 | d2 | air | asphere |
| 3 | -89.845 | 0.82 | 1.883 / 40.76 | element 2, asphere |
| 4 | 6.252 | 2.41 | air | asphere |
| 5 | 36.538 | 2.14 | 1.94595 / 17.98 | element 3 |
| 6 | -20.686 | 0.2 | air |  |
| 7 | -15.473 | 0.7 | 1.883 / 40.76 | element 4 |
| 8 | -705.49 | d8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.371 | 2.7 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -12.63 | 0.1 | air | asphere |
| 12 | 4.84 | 1.3 | 1.59201 / 67.02 | element 6 |
| 13 | 8.993 | 0.8 | 2.0017 / 20.64 | element 7 |
| 14 | 3.169 | d14 | air |  |
| 15 | -175.389 | 2.05 | 2.0017 / 20.64 | element 8, asphere |
| 16 | -15.339 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.36696E-21 | -3.07965E-07 | 1.40121E-09 | 8.27669E-11 |
| 2 | 0 | 1.06767E-05 | -7.16715E-07 | 1.70324E-08 | -3.34505E-11 |
| 3 | 0 | 4.52338E-05 | 1.74362E-06 | -8.2088E-08 | 1.09382E-09 |
| 4 | 0 | -5.26435E-05 | 9.38403E-06 | -4.26308E-07 | 1.16873E-08 |
| 8 | -3.68 | -2.58689E-04 | 7.09681E-06 | -7.55479E-07 | 1.66474E-08 |
| 10 | 0 | -8.26225E-04 | 2.4265E-05 | -2.03186E-06 | 2.44772E-07 |
| 11 | 0 | 6.51537E-04 | 4.56976E-05 | -3.582E-06 | 4.02796E-07 |
| 15 | 0 | 8.11366E-05 | 1.01901E-05 | -3.84282E-07 | 5.3361E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 18 in text.md |
| f_2 | focal length | position 2 | 11.98 | mm | 0.0479 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
