# Zoom lens, 18 elements, 12.5 to 31.25 mm, f/3.5

- lens: US9329372B2/embodiment-1
- source: US9329372B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.5 to 31.25
- f_number: 3.5
- half_field_deg: 51.21 to 26.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 3 aspheric surfaces. The focal length is 12.5 to 31.25 mm at
f/3.5, with a half field of 51.21 to 26.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 12.5 | 3.5 | 51.21 | 28.2 | 1.65 | 23.3 |
| 2 | 18.75 | 3.5 | 39.67 | 18.14 | 17.73 | 17.28 |
| 3 | 31.25 | 3.5 | 26.45 | 10.94 | 40.53 | 1.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.91896 | 2.565 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 27.1535 | 12.46346 | air |  |
| 3 | 49.07729 | 1.71 | 1.76385 / 48.56 | element 2 |
| 4 | 22.15839 | 14.36164 | air |  |
| 5 | -64.84229 | 1.71 | 1.696797 / 55.53 | element 3 |
| 6 | 45.13753 | 0.33776 | air |  |
| 7 | 40.02401 | 4.44257 | 1.85478 / 24.8 | element 4 |
| 8 | 95.67024 | 1.98832 | air |  |
| 9 | 94.98543 | 6.50372 | 1.59522 / 67.74 | element 5 |
| 10 | -53.0889 | 0.18564 | air |  |
| 11 | -249.42636 | 1.71 | 1.772499 / 49.6 | element 6 |
| 12 | 75.90246 | d12 | air |  |
| 13 | 52.07986 | 9.27522 | 1.620411 / 60.29 | element 7 |
| 14 | -32.68704 | 1.2 | 1.85478 / 24.8 | element 8 |
| 15 | -65.34371 | 0.171 | air |  |
| 16 | 272.54183 | 5.14077 | 1.583126 / 59.38 | element 9, asphere |
| 17 | -67.84118 | d17 | air | asphere |
| 18 | -57.79581 | 1 | 1.882997 / 40.76 | element 10 |
| 19 | 23.99271 | 3.2719 | 1.808095 / 22.76 | element 11 |
| 20 | 138.68879 | d20 | air |  |
| 21 | infinity | 1.97548 | air | stop |
| 22 | 34.918 | 3.24931 | 1.58913 / 61.14 | element 12 |
| 23 | -319.68817 | 7 | air |  |
| 24 | 54.11174 | 1.5 | 1.800999 / 34.97 | element 13 |
| 25 | 17.05312 | 4.40938 | 1.717362 / 29.5 | element 14 |
| 26 | -61.7006 | 0.2 | air |  |
| 27 | -162.07811 | 1 | 1.800999 / 34.97 | element 15 |
| 28 | 22.00702 | 3.71101 | 1.496999 / 81.54 | element 16 |
| 29 | -190.19744 | 0.99405 | air |  |
| 30 | -692.87917 | 4.23771 | 1.496999 / 81.54 | element 17 |
| 31 | -16.62727 | 1.2825 | 1.85478 / 24.8 | element 18 |
| 32 | -37.8864 | 42.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.17866E-06 | -1.9201E-09 | 2.61505E-12 | -1.54892E-15 | 6.8539E-19 |
| 16 | 0 | -9.59888E-06 | 1.816E-08 | -1.07471E-10 | 2.56594E-13 | -2.92447E-16 |
| 17 | 0 | -7.03453E-06 | 2.19484E-08 | -1.21795E-10 | 3.13899E-13 | -3.71003E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.84 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.84 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 31.25 | mm | 0.125 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.84 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
