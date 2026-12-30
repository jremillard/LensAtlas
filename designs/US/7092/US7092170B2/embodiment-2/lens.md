# Zoom lens, 7 elements, 8.068 to 23.275 mm, f/2.77 to 5.01

- lens: US7092170B2/embodiment-2
- source: US7092170B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.068 to 23.275
- f_number: 2.77 to 5.01
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 8.068 to 23.275 mm at f/2.77 to 5.01. The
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
| 1 | 8.068 | 2.77 | not given | 18.96 | 5.52 | 3.79 |
| 2 | 13.438 | 3.59 | not given | 8.95 | 12.09 | 2.77 |
| 3 | 23.275 | 5.01 | not given | 2 | 21.96 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.77377 / 47.18 | element 1 |
| 2 | 6.812 | 2.2 | air | asphere |
| 3 | 12.179 | 2.35 | 1.90367 / 31.32 | element 2 |
| 4 | 40.524 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 14.507 | 2.12 | 1.7433 / 49.33 | element 3, asphere |
| 7 | -37.838 | 0.1 | air | asphere |
| 8 | 5.549 | 2.04 | 1.48749 / 70.23 | element 4 |
| 9 | 11.872 | 1.13 | 1.80518 / 25.42 | element 5 |
| 10 | 4.276 | 1.28 | air |  |
| 11 | 98.456 | 1.86 | 1.51633 / 64.14 | element 6 |
| 12 | -27.195 | d12 | air | asphere |
| 13 | 27.602 | 1.97 | 1.60311 / 60.7 | element 7 |
| 14 | -31.375 | d14 | air |  |
| 15 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.661 | -1.18095E-05 | -5.16857E-07 | -8.68102E-10 | -3.63804E-11 |
| 6 | 7.386 | -5.88389E-04 | -1.77024E-05 | 2.94038E-10 | -1.44443E-08 |
| 7 | -35.173 | -3.16877E-04 | -9.1237E-06 | 1.33506E-07 | -2.25341E-10 |
| 12 | 0 | -1.33259E-04 | -1.89869E-05 | 1.62043E-06 | -1.96646E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.068 | mm | 0.0323 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.438 | mm | 0.0538 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 23.275 | mm | 0.0931 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
