# Zoom lens, 14 elements, 24.73 to 67.9 mm, f/4.12

- lens: US11353690B2/embodiment-6
- source: US11353690B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.73 to 67.9
- f_number: 4.12
- half_field_deg: 41.18 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 3 aspheric surfaces. The focal length is 24.73 to 67.9
mm at f/4.12, with a half field of 41.18 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.73 | 4.12 | 41.18 | 27.38 | 1.16 | 2.92 | 4.24 | 1 | 17.983635 |
| 2 | 40.97 | 4.12 | 27.84 | 9.25 | 3.25 | 2.86 | 11.15 | 6.32 | 21.909387 |
| 3 | 67.9 | 4.12 | 17.67 | 1 | 8.04 | 5.39 | 18.02 | 1.03 | 50.565973 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.084 | 2.39 | 1.64 / 60.1 | element 1 |
| 2 | 23.954 | 12.15 | air |  |
| 3 | -250.581 | 2 | 1.741 / 52.6 | element 2 |
| 4 | 31.004 | 6 | 1.8081 / 22.8 | element 3 |
| 5 | 45.851 | d5 | air |  |
| 6 | 26.002 | 1.42 | 1.874 / 35.3 | element 4, asphere |
| 7 | 13.692 | 8.44 | 1.816 / 46.6 | element 5 |
| 8 | -193.145 | 4.32 | air |  |
| 9 | 31.938 | 2.46 | 1.8515 / 40.8 | element 6 |
| 10 | 139.412 | d10 | air |  |
| 11 | 135.58 | 0.8 | 1.5927 / 35.3 | element 7 |
| 12 | 16.446 | d12 | air | asphere |
| 13 | infinity | 0.1 | air | stop |
| 14 | 23.592 | 1.65 | 1.43875 / 94.9 | element 8 |
| 15 | 128.239 | 1.98 | air |  |
| 16 | -24.98 | 1.12 | 1.741 / 52.6 | element 9, asphere |
| 17 | 19.504 | 4.59 | 1.43875 / 94.9 | element 10 |
| 18 | -16.386 | d18 | air |  |
| 19 | 44.545 | 6.34 | 1.53775 / 74.7 | element 11 |
| 20 | -34.913 | 0.2 | air |  |
| 21 | -78.92 | 1.5 | 1.53775 / 74.7 | element 12 |
| 22 | -59.065 | d22 | air |  |
| 23 | -159.676 | 1.09 | 1.72916 / 54.7 | element 13 |
| 24 | 23.468 | 8.57 | air |  |
| 25 | 50.846 | 5.35 | 1.874 / 35.3 | element 14 |
| 26 | -499.293 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.08912E-06 | -1.69239E-08 | 4.92999E-11 | -5.25597E-14 |
| 12 | 0 | 6.09055E-05 | 5.60809E-08 | 1.15563E-08 | -3.57588E-11 |
| 16 | 0 | 3.57559E-05 | -4.4735E-09 | 6.77547E-09 | -4.71633E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.73 | mm | 0.0989 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.99 | mm | 0.072 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 40.97 | mm | 0.164 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.9 | mm | 0.0876 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.63 | mm | 0.203 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
