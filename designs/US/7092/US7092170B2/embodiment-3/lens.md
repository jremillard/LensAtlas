# Zoom lens, 7 elements, 8.068 to 23.275 mm, f/2.86 to 5.29

- lens: US7092170B2/embodiment-3
- source: US7092170B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.068 to 23.275
- f_number: 2.86 to 5.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 5 aspheric surfaces. The focal length is 8.068 to 23.275 mm at f/2.86 to 5.29. The
table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 8.068 | 2.86 | not given | 18.61 | 4.6 | 3.38 |
| 2 | 13.438 | 3.83 | not given | 9.15 | 11.63 | 2 |
| 3 | 23.275 | 5.29 | not given | 1.24 | 20.83 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.8061 / 40.92 | element 1 |
| 2 | 8.753 | 2.71 | air |  |
| 3 | 29.169 | 2.35 | 1.84666 / 23.78 | element 2, asphere |
| 4 | -102.659 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 14.14 | 2.1 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -24.946 | 0.1 | air | asphere |
| 8 | 5.904 | 2.08 | 1.691 / 54.82 | element 4 |
| 9 | 13.607 | 1.37 | 1.80518 / 25.42 | element 5 |
| 10 | 4.124 | 1.46 | air |  |
| 11 | -131.935 | 1.47 | 1.51633 / 64.14 | element 6 |
| 12 | -75.52 | d12 | air | asphere |
| 13 | 23.098 | 2.22 | 1.60311 / 60.7 | element 7 |
| 14 | -22.809 | d14 | air |  |
| 15 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.74375E-05 | -8.37511E-06 | 4.11074E-07 | -5.2866E-09 |
| 4 | 0 | -6.94729E-05 | -7.63117E-06 | 3.77509E-07 | -5.46523E-09 |
| 6 | 6.643 | -6.0202E-04 | -5.51363E-06 | -7.20229E-07 | 8.33261E-09 |
| 7 | -0.55 | -2.31108E-04 | 1.70053E-06 | -6.41632E-07 | 1.97033E-08 |
| 12 | 0 | 1.51066E-04 | -5.40629E-06 | 4.30502E-07 | -1.1532E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.068 | mm | 0.0323 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 13.438 | mm | 0.0538 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 23.275 | mm | 0.0931 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
