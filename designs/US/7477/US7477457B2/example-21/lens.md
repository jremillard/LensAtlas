# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.08 to 5.05

- lens: US7477457B2/example-21
- source: US7477457B2
- example: Example 21, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.08 to 5.05
- half_field_deg: 40.375 to 8.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.08 to 5.05, with a half field of 40.375 to 8.91 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.08 | 40.375 | 0.74 | 11.11 | 2.72 | 2.6 |
| 2 | 12.01 | 5.02 | 18.155 | 0.99 | 3.28 | 9.93 | 2.99 |
| 3 | 24.29 | 5.05 | 8.91 | 13.33 | 0.91 | 10.06 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.541 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 15.611 | 0.24 | air |  |
| 3 | 15.754 | 3 | 1.83481 / 42.71 | element 2 |
| 4 | 86.752 | d4 | air |  |
| 5 | 689.472 | 0.82 | 1.883 / 40.76 | element 3 |
| 6 | 5.858 | 2.64 | air | asphere |
| 7 | 187.16 | 1.74 | 2.10227 / 17.1 | element 4 |
| 8 | -20.892 | 0.11 | air |  |
| 9 | -17.292 | 0.8 | 1.883 / 40.76 | element 5 |
| 10 | -218.644 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.786 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.671 | 0.1 | air | asphere |
| 14 | 5.093 | 1.45 | 1.59201 / 67.02 | element 7 |
| 15 | 13.011 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.389 | d16 | air |  |
| 17 | 26.835 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -20.472 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.01634E-06 | 1.74636E-05 | -9.27328E-07 | 8.36328E-09 |
| 10 | 335.081 | -2.97735E-04 | 3.50224E-06 | -1.54842E-07 | 0 |
| 12 | 0 | -9.17134E-04 | 1.14404E-05 | -5.40338E-06 | 5.59156E-07 |
| 13 | 0 | 4.20917E-04 | 2.06348E-05 | -7.89133E-06 | 8.16743E-07 |
| 17 | 0 | 4.79555E-05 | 7.02757E-06 | -2.32832E-07 | 3.8742E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 21 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 21 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
