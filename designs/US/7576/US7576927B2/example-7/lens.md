# Zoom lens, 8 elements, 6.62 to 32.03 mm, f/3.92 to 6

- lens: US7576927B2/example-7
- source: US7576927B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 32.03
- f_number: 3.92 to 6
- half_field_deg: 31.435 to 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.62 to
32.03 mm at f/3.92 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.92 | 31.435 | 0.71 | 15.87 | 3.88 | 4.09 |
| 2 | 14.44 | 5.09 | 14.61 | 5.73 | 8.1 | 8.34 | 5.74 |
| 3 | 32.03 | 6 | 6.86 | 11.73 | 1.77 | 13.07 | 8.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.228 | 3.13 | 1.497 / 81.54 | element 1, asphere |
| 2 | -39.416 | d2 | air | asphere |
| 3 | -17.053 | 0.79 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.915 | 1.62 | air | asphere |
| 5 | 8.938 | 1.62 | 1.92286 / 18.9 | element 3 |
| 6 | 14.637 | d6 | air |  |
| 7 | infinity | -0.2 | air | stop |
| 8 | 5.928 | 1.42 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -32.457 | 0.46 | air | asphere |
| 10 | 8.74 | 1.89 | 1.56883 / 56.36 | element 5 |
| 11 | -26.44 | 0.01 | 1.56384 / 60.67 | element 6 |
| 12 | -26.44 | 0.56 | 1.80518 / 25.42 | element 7 |
| 13 | 3.865 | d13 | air |  |
| 14 | 14.479 | 2.31 | 1.65412 / 39.68 | element 8 |
| 15 | -39.388 | d15 | air |  |
| 16 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.57 | air |  |
| 18 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.694 | 6.14212E-06 | 2.651E-07 | 9.42196E-09 | -3.84274E-12 |
| 2 | -24.719 | -3.26002E-05 | 1.23035E-06 | -1.54692E-09 | 1.34047E-11 |
| 3 | -24.002 | 2.28397E-04 | -4.71199E-06 | 1.06101E-08 | 4.53768E-10 |
| 4 | -0.448 | 6.98069E-04 | 2.90492E-06 | -2.7084E-08 | -7.27663E-09 |
| 8 | -0.263 | -1.68267E-04 | 4.60773E-05 | -1.56338E-06 | 4.67614E-07 |
| 9 | 29.398 | 5.45975E-04 | 3.91554E-05 | 5.61313E-07 | 3.74597E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 14.44 | mm | 0.0578 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 32.03 | mm | 0.128 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
