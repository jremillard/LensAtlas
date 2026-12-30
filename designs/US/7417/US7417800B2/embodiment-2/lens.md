# Zoom lens, 9 elements, 6.28 to 16.6 mm, f/2.9 to 5.6

- lens: US7417800B2/embodiment-2
- source: US7417800B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 16.6
- f_number: 2.9 to 5.6
- half_field_deg: 31 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 6.28 to 16.6 mm at f/2.9 to 5.6, with a half field of 31 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 31 | 12.92 | 3.5 | 1.71 | 3.56 | 0.583244 |
| 2 | 10.2 | 4.1 | 19.6 | 7.65 | 7.7 | 5.51 | 0.84 | 0.571199 |
| 3 | 16.6 | 5.6 | 12.1 | 1 | 6.54 | 12.76 | 1.39 | 0.568092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.8061 / 40.9 | element 1 |
| 2 | 7.773 | 2.02 | air | asphere |
| 3 | infinity | 6.8 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.55 | 0.7 | 1.66657 / 58.3 | element 2 |
| 6 | 10.144 | 1.41 | 1.84666 / 23.8 | element 3 |
| 7 | 21.616 | d7 | air |  |
| 8 | 8.008 | 1.64 | 1.58375 / 63.1 | element 4, asphere |
| 9 | -39.545 | 1.16 | air | asphere |
| 10 | 5.431 | 1.57 | 1.48912 / 69.9 | element 5 |
| 11 | 10.432 | 0.6 | 1.80586 / 28.4 | element 6 |
| 12 | 3.401 | 0.2 | air |  |
| 13 | 3.592 | 1.2 | 1.56174 / 45.4 | element 7 |
| 14 | 4.983 | d14 | air |  |
| 15 | 13.062 | 1.24 | 1.61244 / 52 | element 8 |
| 16 | 40.846 | d16 | air |  |
| 17 | -15.286 | 1.81 | 1.6935 / 53.2 | element 9, asphere |
| 18 | -8.972 | d18 | air | asphere |
| 19 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.51 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.5414E-04 | -4.178E-06 | 1.5665E-08 |
| 8 | 0 | -2.2838E-05 | 7.0463E-07 | 0 |
| 9 | 0 | 2.3841E-04 | 0 | 0 |
| 17 | 0 | -7.9203E-04 | 0 | 0 |
| 18 | 0 | -6.2617E-04 | -7.6557E-06 | 3.1585E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.0088 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.6 | mm | 0.0664 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
