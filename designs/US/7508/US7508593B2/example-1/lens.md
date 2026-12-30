# Zoom lens, 9 elements, 6.41 to 38 mm, f/3.51 to 5.02

- lens: US7508593B2/example-1
- source: US7508593B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.41 to 38
- f_number: 3.51 to 5.02
- half_field_deg: 30.34 to 5.295
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 9 elements and
5 aspheric surfaces. The focal length is 6.41 to 38 mm at f/3.51 to 5.02. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.41 | 3.51 | 30.34 | 0.7 | 9.45 | 15.13 | 3.92 | 6.89 |
| 2 | 15.44 | 3.96 | 12.8 | 6.33 | 3.81 | 8.34 | 10.84 | 6.69 |
| 3 | 38 | 5.02 | 5.295 | 9.65 | 0.5 | 0.5 | 22.41 | 3.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -130.174 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 43.086 | 0.94 | air |  |
| 3 | infinity | 13.8 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 16.322 | 2.56 | 1.76802 / 49.24 | element 2 |
| 6 | -47.877 | d6 | air | asphere |
| 7 | -35.713 | 1 | 1.8061 / 40.92 | element 3 |
| 8 | 5.604 | 2.17 | air | asphere |
| 9 | 14.804 | 1.56 | 1.92286 / 20.88 | element 4 |
| 10 | 41.407 | d10 | air |  |
| 11 | 18.499 | 1.39 | 1.92286 / 20.88 | element 5 |
| 12 | 29.001 | 0.8 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.547 | 4.15 | 1.497 / 81.54 | element 6, asphere |
| 15 | -13.837 | 0.2 | air | asphere |
| 16 | 48.789 | 3.81 | 1.618 / 63.33 | element 7 |
| 17 | -7.488 | 0.65 | 1.64769 / 33.79 | element 8 |
| 18 | 7.488 | d18 | air |  |
| 19 | 19.943 | 2.32 | 1.52542 / 55.78 | element 9 |
| 20 | -25.502 | d20 | air | asphere |
| 21 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.53951E-05 | 7.45682E-08 | -9.62928E-09 | 1.38032E-10 |
| 8 | 0 | -8.42944E-04 | -9.21809E-06 | -5.4573E-08 | -2.27292E-08 |
| 14 | 0 | -2.70333E-04 | -3.78969E-07 | -5.13874E-08 | -1.72465E-09 |
| 15 | 0 | 1.57395E-04 | 3.03758E-07 | -1.03104E-07 | 0 |
| 20 | 0 | 1.54489E-04 | -3.15169E-06 | 1.49728E-07 | -4.48517E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.44 | mm | 0.0618 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 38 | mm | 0.152 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
