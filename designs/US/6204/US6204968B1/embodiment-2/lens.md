# Zoom lens, 8 elements, 38.2 to 147 mm, f/3.55 to 9.57

- lens: US6204968B1/embodiment-2
- source: US6204968B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.2 to 147
- f_number: 3.55 to 9.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having a camera shake
compensating function". It has 8 elements and 5 aspheric surfaces. The focal length is 38.2 to 147
mm at f/3.55 to 9.57. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.2 | 3.55 | not given | 3.928 | 21.121 | 5.849646 |
| 2 | 147 | 9.57 | not given | 33.619 | 2.875 | 74.10877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.916 | 1.571 | 1.84666 / 23.82 | element 1 |
| 2 | 23.932 | 0.687 | air |  |
| 3 | 23.477 | 4.517 | 1.5168 / 64.2 | element 2 |
| 4 | 69.47 | d4 | air |  |
| 5 | -30.365 | 1.277 | 1.76683 / 49.47 | element 3, asphere |
| 6 | 21.645 | 1.964 | air | asphere |
| 7 | 25.792 | 2.602 | 1.8335 / 21 | element 4 |
| 8 | -259.608 | 1.915 | air |  |
| 9 | 25.444 | 1.669 | 1.8335 / 21 | element 5 |
| 10 | 12.325 | 4.822 | 1.51178 / 69.07 | element 6 |
| 11 | -14.971 | 1.08 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -41.831 | 3.634 | 1.84506 / 23.66 | element 7, asphere |
| 14 | -24.936 | 3.044 | air | asphere |
| 15 | -14.963 | 1.178 | 1.7545 / 51.57 | element 8 |
| 16 | -2311.924 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.008E-04 | 1.7197E-06 | -1.7247E-08 | 8.2125E-11 | -7.2093E-13 |
| 6 | 0 | -5.2707E-05 | 1.5108E-06 | 3.3309E-09 | -1.7757E-10 | 6.0417E-15 |
| 11 | 0 | 1.2379E-05 | 5.9111E-07 | -4.0424E-08 | 9.7489E-10 | -9.0941E-12 |
| 13 | 0 | 1.7108E-05 | -2.8707E-07 | 5.7772E-09 | -4.8868E-11 | 1.6153E-13 |
| 14 | 0 | -4.5301E-06 | -3.1847E-07 | 5.6666E-09 | -4.7316E-11 | 1.3749E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.2 | mm | 0.153 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 147 | mm | 0.588 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
