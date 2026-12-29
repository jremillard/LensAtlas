# Zoom lens, 9 elements, 39 to 102 mm, f/4.26 to 8.8

- lens: US5646787A/embodiment-4
- source: US5646787A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 4.26 to 8.8
- half_field_deg: 28.3 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 39 to 102 mm at f/4.26 to 8.8, with a half field of 28.3 to
11.85 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.26 | 28.3 | 4.221 | 14.9943 | 8.997035 |
| 2 | 63.1 | 6.22 | 18.55 | 16.1911 | 7.0434 | 27.312164 |
| 3 | 102 | 8.8 | 11.85 | 25.9893 | 1.3371 | 55.114161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.2298 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 53.2737 | 0.15 | air |  |
| 3 | 36.746 | 3 | 1.6968 / 56.49 | element 2 |
| 4 | 170.0233 | d4 | air |  |
| 5 | -20.8175 | 2 | 1.84666 / 23.78 | element 3, asphere |
| 6 | -11.9217 | 1.324 | 1.8044 / 39.58 | element 4 |
| 7 | -69.0696 | 0.7 | air |  |
| 8 | infinity | 3.207 | air | stop |
| 9 | 23.468 | 3 | 1.80518 / 25.43 | element 5 |
| 10 | 12.6265 | 5.65 | 1.617 / 62.79 | element 6 |
| 11 | -22.0127 | d11 | air | asphere |
| 12 | -41.8686 | 1.5 | 1.60311 / 60.7 | element 7 |
| 13 | -71.903 | 3.5 | 1.5927 / 35.29 | element 8 |
| 14 | -19.9669 | 3.983 | air |  |
| 15 | -14.4128 | 1.5 | 1.72916 / 54.68 | element 9, asphere |
| 16 | 541.6962 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.9242E-06 | -8.7733E-08 | 1.4937E-10 | -1.7E-11 |
| 11 | 0 | 2.9727E-05 | -1.0938E-07 | 2.7302E-09 | -3.1071E-11 |
| 15 | -0.3437 | 1.406E-05 | -1.853E-08 | -6.1387E-11 | -3.813E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.31 | mm | 0.109 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.11 | mm | 0.22 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
