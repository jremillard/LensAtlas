# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.1 to 4.96

- lens: US7477457B2/example-5
- source: US7477457B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.1 to 4.96
- half_field_deg: 40.075 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.1 to 4.96, with a half field of 40.075 to 8.81 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.1 | 40.075 | 0.72 | 11.01 | 2.77 | 2.83 |
| 2 | 12.01 | 4.44 | 17.635 | 5.21 | 3.94 | 8.18 | 3 |
| 3 | 24.29 | 4.96 | 8.81 | 13.32 | 0.73 | 10.05 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.173 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 16.537 | 0.2 | air |  |
| 3 | 18.252 | 3.06 | 1.883 / 40.76 | element 2 |
| 4 | -4161.584 | d4 | air |  |
| 5 | -44.093 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 6.129 | 2.67 | air | asphere |
| 7 | -897.611 | 1.86 | 1.92286 / 18.9 | element 4 |
| 8 | -16.194 | 0.68 | 1.83481 / 42.71 | element 5 |
| 9 | -75.584 | d9 | air | asphere |
| 10 | infinity | 0.1 | air | stop |
| 11 | 5.515 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 12 | -10.975 | 0.1 | air | asphere |
| 13 | 5.494 | 1.36 | 1.59201 / 67.02 | element 7 |
| 14 | 12.85 | 0.8 | 2.00069 / 25.46 | element 8 |
| 15 | 3.429 | d15 | air |  |
| 16 | 19.614 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 17 | -27.158 | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.01152E-04 | -5.53549E-06 | 1.09307E-07 | -9.22389E-10 |
| 6 | 0 | 1.24289E-04 | 2.52204E-05 | -1.55015E-06 | 3.87174E-08 |
| 9 | 15.88 | -2.56363E-04 | 3.83459E-07 | -1.74921E-07 | 0 |
| 11 | 0 | -9.56239E-04 | -9.52999E-06 | -3.92591E-07 | 1.39818E-07 |
| 12 | 0 | 4.88481E-04 | -6.29539E-06 | 4.03797E-07 | 1.15552E-07 |
| 16 | 0 | 3.7425E-05 | 1.03247E-05 | -3.4363E-07 | 5.32503E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
