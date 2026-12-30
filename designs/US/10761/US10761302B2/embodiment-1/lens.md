# Zoom lens, 18 elements, 24.35 to 362.58 mm, f/3.5 to 5.6

- lens: US10761302B2/embodiment-1
- source: US10761302B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.35 to 362.58
- f_number: 3.5 to 5.6
- half_field_deg: 37.66 to 3.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 3 aspheric surfaces. The focal length is 24.35 to 362.58 mm at f/3.5 to 5.6, with a
half field of 37.66 to 3.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.22 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.35 | 3.5 | 37.66 | 2.81 | 102.36 | 52.42 | 5.73 | 26.47 |
| 2 | 148.31 | 4.97 | 8.29 | 70.6 | 34.57 | 5.99 | 26.93 | 51.71 |
| 3 | 362.58 | 5.6 | 3.41 | 99.66 | 5.51 | 5.7 | 26.72 | 52.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 595.263 | 4.82 | 1.9165 / 31.6 | element 1 |
| 2 | 125.244 | 15.31 | 1.497 / 81.5 | element 2 |
| 3 | -1226.333 | 0.44 | air |  |
| 4 | 180.174 | 7.09 | 1.59522 / 67.7 | element 3 |
| 5 | 618.854 | 0.44 | air |  |
| 6 | 121.469 | 9.16 | 1.76385 / 48.5 | element 4 |
| 7 | 723.265 | d7 | air | asphere |
| 8 | 1485.495 | 2.92 | 1.85135 / 40.1 | element 5 |
| 9 | 30.037 | 17.48 | air | asphere |
| 10 | -54.315 | 2.04 | 1.76385 / 48.5 | element 6 |
| 11 | 187.867 | 0.44 | air |  |
| 12 | 100.672 | 9.9 | 1.85478 / 24.8 | element 7 |
| 13 | -70.683 | 2.49 | air |  |
| 14 | -53.64 | 2.04 | 1.59522 / 67.7 | element 8 |
| 15 | -127.531 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 45.212 | 10.85 | 1.85135 / 40.1 | element 9 |
| 18 | 163.325 | 8.8 | air | asphere |
| 19 | 101.147 | 2.58 | 2.001 / 29.1 | element 10 |
| 20 | 31.347 | 11.87 | 1.43875 / 94.9 | element 11 |
| 21 | -76.578 | 2.9 | air |  |
| 22 | 58.186 | 4.79 | 1.59522 / 67.7 | element 12 |
| 23 | -862.161 | 1.75 | 2.001 / 29.1 | element 13 |
| 24 | 1165.004 | d24 | air |  |
| 25 | -163.399 | 4.44 | 1.95906 / 17.5 | element 14 |
| 26 | -50.177 | 1.75 | 1.85135 / 40.1 | element 15 |
| 27 | 54.01 | d27 | air |  |
| 28 | 184.212 | 13.81 | 1.48749 / 70.2 | element 16 |
| 29 | -52.149 | 2.19 | 2.00069 / 25.5 | element 17 |
| 30 | -95.891 | 4.67 | air |  |
| 31 | 180.884 | 9.19 | 1.48749 / 70.2 | element 18 |
| 32 | -95.118 | 37.15 | air |  |
| 33 | infinity | 3 | 1.51633 / 64.1 |  |
| 34 | infinity | 10.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -2.05264 | 4.89649E-07 | -1.1849E-09 | 2.71167E-12 |
| 9 | -1.193383 | -5.59156E-07 | -4.72447E-10 | 3.31845E-13 |
| 18 | -20.1478 | 1.51259E-06 | -1.49681E-10 | -1.55675E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.35 | mm | 0.0974 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 50.02 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 148.31 | mm | 0.593 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 50.02 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 362.58 | mm | 1.45 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 50.02 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
