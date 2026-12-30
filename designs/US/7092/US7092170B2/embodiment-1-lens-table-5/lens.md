# Zoom lens, 6 elements, 8.068 to 23.274 mm, f/2.9 to 5.2

- lens: US7092170B2/embodiment-1-lens-table-5
- source: US7092170B2
- example: Embodiment 1 lens table 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.068 to 23.274
- f_number: 2.9 to 5.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus". It has 6
elements and 3 aspheric surfaces. The focal length is 8.068 to 23.274 mm at f/2.9 to 5.2. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 8.068 | 2.9 | not given | 18.78 | 7.45 | 3.29 |
| 2 | 13.986 | 3.87 | not given | 8.34 | 14.41 | 2.34 |
| 3 | 23.274 | 5.2 | not given | 1.54 | 23.06 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.77377 / 47.18 | element 1 |
| 2 | 8.155 | 3.36 | air | asphere |
| 3 | 15.204 | 1.65 | 1.84666 / 23.78 | element 2 |
| 4 | 38.711 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 8.232 | 2.99 | 1.51633 / 64.14 | element 3, asphere |
| 7 | -15.571 | 0.1 | air | asphere |
| 8 | 9.472 | 2.09 | 1.6968 / 55.53 | element 4 |
| 9 | -50 | 1 | 1.68893 / 31.16 | element 5 |
| 10 | 4.569 | d10 | air |  |
| 11 | 40.201 | 2.5 | 1.76802 / 49.23 | element 6 |
| 12 | -33.383 | d12 | air |  |
| 13 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.55 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.224 | 1.15285E-04 | 8.39751E-07 | -2.79967E-08 | 3.18923E-10 |
| 6 | -0.726 | -3.47679E-04 | -2.49225E-05 | 6.50686E-07 | -7.77039E-08 |
| 7 | 1.958 | -1.35093E-04 | -2.32879E-05 | 2.62867E-07 | -4.12333E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.068 | mm | 0.0323 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 13.986 | mm | 0.0559 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_3 | focal length | position 3 | 23.274 | mm | 0.0931 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
