# Zoom lens, 16 elements, 22.6 to 78 mm, f/4.24 to 7.28

- lens: US6046852A/embodiment-1
- source: US6046852A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.6 to 78
- f_number: 4.24 to 7.28
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Lens system with image blur correction". It has 16
elements and one aspheric surface. The focal length is 22.6 to 78 mm at f/4.24 to 7.28. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 22.6 | 4.24 | not given | 1.845 | 11.379 | 5.3 | 33.801869 |
| 2 | 50.5 | 6.22 | not given | 12.505 | 4.4 | 1.623 | 55.836734 |
| 3 | 78 | 7.28 | not given | 19.997 | 2 | 1 | 66.836765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 971.931 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 88.101 | 6.55 | 1.58913 / 61.11 | element 2 |
| 3 | -137.987 | 0.1 | air |  |
| 4 | 36.312 | 4.25 | 1.713 / 53.93 | element 3 |
| 5 | 99.372 | d5 | air |  |
| 6 | 39.377 | 1.1 | 1.8042 / 46.5 | element 4 |
| 7 | 10.701 | 4.4 | air |  |
| 8 | -32.341 | 0.95 | 1.7545 / 51.57 | element 5 |
| 9 | 21.282 | 0.3 | air |  |
| 10 | 17.036 | 3.7 | 1.75 / 25.14 | element 6 |
| 11 | -40.855 | 0.94 | air |  |
| 12 | -16.652 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -66.585 | d13 | air | stop |
| 14 | infinity | 0.5 | air |  |
| 15 | 75.184 | 1.5 | 1.62041 / 60.29 | element 8 |
| 16 | -61.919 | 0.5 | air |  |
| 17 | 33.676 | 1.215 | 1.51728 / 69.43 | element 9 |
| 18 | 26.682 | 1 | air |  |
| 19 | 16.915 | 1.215 | 1.51728 / 69.43 | element 10 |
| 20 | 24.253 | 1.5 | air |  |
| 21 | -61.919 | 1.31 | 1.62041 / 60.29 | element 11 |
| 22 | -32.276 | 0.11 | air |  |
| 23 | 18.287 | 4.71 | 1.51742 / 52.15 | element 12 |
| 24 | -14.95 | 1.36 | 1.80741 / 31.59 | element 13 |
| 25 | 126.06 | d25 | air |  |
| 26 | 34.239 | 4.82 | 1.51823 / 58.96 | element 14 |
| 27 | -19.452 | 1.47 | air |  |
| 28 | -106.937 | 0.1 | 1.5179 / 52.31 | element 15, asphere |
| 29 | -45.739 | 1.4 | 1.805 / 40.97 | element 16 |
| 30 | 42.176 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | -1.047E-04 | -3.4147E-07 | -5.1713E-10 | -1.4464E-11 | -1.0659E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
