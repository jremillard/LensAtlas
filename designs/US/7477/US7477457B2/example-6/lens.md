# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.12 to 4.94

- lens: US7477457B2/example-6
- source: US7477457B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.12 to 4.94
- half_field_deg: 40.08 to 8.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.12 to 4.94, with a half field of 40.08 to 8.81 degrees. The table gives 3 positions.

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
| 1 | 5.06 | 3.12 | 40.08 | 0.72 | 10.77 | 2.77 | 2.85 |
| 2 | 12.01 | 4.57 | 17.71 | 4.78 | 3.71 | 8.47 | 3.06 |
| 3 | 24.29 | 4.94 | 8.81 | 13.23 | 0.66 | 10.05 | 2.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.739 | 0.81 | 1.94595 / 17.98 | element 1 |
| 2 | 16.355 | 0.21 | air |  |
| 3 | 18.106 | 3.01 | 1.883 / 40.76 | element 2 |
| 4 | 846.562 | d4 | air |  |
| 5 | -52.113 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.19 | 2.65 | air | asphere |
| 7 | -235.098 | 1.86 | 1.94595 / 17.98 | element 4 |
| 8 | -15.562 | 0.09 | air |  |
| 9 | -14.315 | 0.8 | 1.883 / 40.76 | element 5 |
| 10 | -41.886 | d10 | air | asphere |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.555 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.974 | 0.1 | air | asphere |
| 14 | 5.438 | 1.38 | 1.59201 / 67.02 | element 7 |
| 15 | 13.503 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.433 | d16 | air |  |
| 17 | 18.727 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -29.343 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 6.008 | 2.0279E-04 | -6.36728E-06 | 1.1532E-07 | -8.37226E-10 |
| 6 | 6.008 | 8.20642E-05 | 2.47151E-05 | -1.53936E-06 | 2.64133E-08 |
| 10 | 6.008 | -2.069E-04 | -2.13247E-06 | 1.58746E-08 | 2.67397E-07 |
| 12 | 0 | -9.21086E-04 | -6.31048E-06 | -1.81135E-06 | 2.67397E-07 |
| 13 | 0 | 4.87773E-04 | 3.10768E-06 | -2.75976E-06 | 3.94656E-07 |
| 17 | 0 | 2.23802E-05 | 1.07437E-05 | -3.48358E-07 | 5.42112E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
