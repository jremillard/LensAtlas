# Zoom lens, 6 elements, 7.89 to 22.74 mm, f/1.84 to 3.54

- lens: US7474472B2/example-2
- source: US7474472B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.89 to 22.74
- f_number: 1.84 to 3.54
- half_field_deg: 30.84 to 10.805
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 6 elements and 5 aspheric surfaces. The focal length is 7.89 to 22.74 mm at f/1.84 to
3.54. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 7.89 | 1.84 | 30.84 | 17.52 | 6.12 | 3.22 |
| 2 | 12.63 | 2.36 | 19.115 | 8.34 | 11.18 | 2.52 |
| 3 | 22.74 | 3.54 | 10.805 | 1.3 | 20.44 | 1.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.369 | 0.85 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 9.86 | 2.17 | air | asphere |
| 3 | 23.496 | 2.4 | 2.0033 / 28.27 | element 2 |
| 4 | -235.853 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.7 | 2.8 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -37.265 | 0.1 | air | asphere |
| 8 | 9.047 | 2.4 | 1.883 / 40.76 | element 4 |
| 9 | 52.604 | 0.5 | 1.78472 / 25.68 | element 5 |
| 10 | 4.574 | d10 | air |  |
| 11 | 171.626 | 2.3 | 1.52542 / 55.78 | element 6 |
| 12 | -11.651 | d12 | air | asphere |
| 13 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.139 | 2.02421E-05 | -9.60379E-07 | 1.58142E-08 | 0 | 0 |
| 2 | -0.491 | -1.25226E-04 | -2.13739E-06 | 7.45918E-08 | -1.10786E-09 | 9.55589E-12 |
| 6 | -0.367 | -1.10084E-04 | -2.26216E-06 | 7.28014E-08 | -4.77178E-10 | 0 |
| 7 | -9.634 | 9.98274E-05 | -2.11753E-06 | 9.22826E-08 | -7.79379E-10 | 0 |
| 12 | -1.098 | 6.8267E-04 | -3.32068E-05 | 1.3259E-06 | -2.29769E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.89 | mm | 0.0316 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.63 | mm | 0.0505 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 22.74 | mm | 0.091 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
