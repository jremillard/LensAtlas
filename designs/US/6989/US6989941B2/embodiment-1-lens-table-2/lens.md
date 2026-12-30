# Zoom lens, 8 elements, 2.95 to 7.95 mm, f/0.96 to 1.96

- lens: US6989941B2/embodiment-1-lens-table-2
- source: US6989941B2
- example: Embodiment 1 lens table 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.95 to 7.95
- f_number: 0.96 to 1.96
- half_field_deg: 62 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.95 to 7.95 mm at f/0.96 to 1.96, with a half field of 62 to
22 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 2.95 | 0.96 | 62 | 11.93 | 8 | 1 | 4.06531 |
| 2 | 7.95 | 1.96 | 22 | 1.84 | 0.71 | 8.3 | 4.061496 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.71 | 0.8 | 1.816 / 46.6 | element 1 |
| 2 | 8.753 | 0.681 | air |  |
| 3 | 11.201 | 0.7 | 1.804 / 46.6 | element 2 |
| 4 | 6.077 | 3.59 | air |  |
| 5 | -11.687 | 1.903 | 1.62004 / 36.3 | element 3 |
| 6 | 10.444 | 2.565 | 1.84666 / 23.8 | element 4 |
| 7 | -60.21 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 9.003 | 5.857 | 1.497 / 81.5 | element 5, asphere |
| 10 | -16.549 | 0.1 | air | asphere |
| 11 | 21.845 | 2.711 | 1.58913 / 61.2 | element 6 |
| 12 | -76.561 | 0.1 | air |  |
| 13 | 66.787 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | 8.383 | 0.882 | air |  |
| 15 | 12.603 | 3.677 | 1.62041 / 60.3 | element 8 |
| 16 | -18.091 | d16 | air |  |
| 17 | infinity | 4 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -0.1563706 | 4.728209E-04 | -7.156535E-04 | 1.447493E-04 | -8.318544E-06 | -1.591019E-06 | -6.372899E-08 | 5.90886E-08 |
| 10 | 1.143404 | 5.749652E-04 | -2.671578E-04 | 1.24133E-04 | 1.22451E-05 | -8.496123E-06 | 1.101385E-06 | -3.958868E-08 |

| surface | A10 |
|---|---|
| 9 | -4.137393E-09 |
| 10 | -6.643363E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| f_2 | focal length | position 2 | 7.95 | mm | 0.0318 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
