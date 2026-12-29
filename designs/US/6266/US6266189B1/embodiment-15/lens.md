# Zoom lens, 19 elements, 30.6 to 165.1 mm, f/4.6 to 5.81

- lens: US6266189B1/embodiment-15
- source: US6266189B1
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.6 to 165.1
- f_number: 4.6 to 5.81
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensating
function". It has 19 elements and one aspheric surface. The focal length is 30.6 to 165.1 mm at
f/4.6 to 5.81. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d24 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.6 | 4.6 | not given | 0.467 | 17.275 | 4.505 | 1.7 | 40.176725 |
| 2 | 64.7 | 5.23 | not given | 17.796 | 8.731 | 1.969 | 9.782 | 44.818635 |
| 3 | 165.1 | 5.81 | not given | 41.243 | 1.714 | 1.36 | 0.628 | 62.52189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.595 | 1.53 | 1.84666 / 23.82 | element 1 |
| 2 | 50.523 | 6.97 | 1.58913 / 61.11 | element 2 |
| 3 | 885.692 | 0.127 | air |  |
| 4 | 47.852 | 5.695 | 1.5168 / 64.2 | element 3 |
| 5 | 218.621 | d5 | air |  |
| 6 | 73.128 | 1.02 | 1.85 / 40.04 | element 4 |
| 7 | 14.317 | 4.42 | air |  |
| 8 | -404.817 | 2.55 | 1.75 / 25.14 | element 5 |
| 9 | -31.873 | 1.02 | 1.7725 / 49.77 | element 6 |
| 10 | 36.869 | 1.105 | air |  |
| 11 | 22.548 | 2.635 | 1.76182 / 26.55 | element 7 |
| 12 | 212.813 | 1.53 | air |  |
| 13 | -45.353 | 1 | 1.7545 / 51.57 | element 8 |
| 14 | 38.34 | 1 | 1.80518 / 25.43 | element 9 |
| 15 | 171.51 | d15 | air | stop |
| 16 | infinity | 1.062 | air |  |
| 17 | 33.59 | 2.125 | 1.5168 / 64.2 | element 10 |
| 18 | 145.888 | 0.085 | air |  |
| 19 | 28.299 | 2.72 | 1.51823 / 58.96 | element 11 |
| 20 | -4683.183 | 0.127 | air |  |
| 21 | 40.246 | 2.38 | 1.5168 / 64.2 | element 12 |
| 22 | -101.132 | 2.125 | air |  |
| 23 | -26.751 | 1.02 | 1.84666 / 23.82 | element 13 |
| 24 | 397.583 | d24 | air |  |
| 25 | 43.689 | 2.55 | 1.51823 / 58.96 | element 14 |
| 26 | -52.186 | 0.127 | air |  |
| 27 | 35.901 | 2.89 | 1.51823 / 58.96 | element 15 |
| 28 | -32.031 | 3.187 | air |  |
| 29 | -70.884 | 0.03 | 1.5179 / 52.31 | element 16, asphere |
| 30 | -58.398 | 1.19 | 1.85 / 40.04 | element 17 |
| 31 | 23.219 | 1.02 | air |  |
| 32 | 68.181 | 2.55 | 1.67339 / 29.25 | element 18 |
| 33 | -66.682 | d33 | air |  |
| 34 | -41.406 | 1.598 | 1.67 / 57.07 | element 19 |
| 35 | -98.91 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 29 | 0 | -6.8521E-05 | -1.0099E-07 | -2.3092E-09 | 1.1744E-10 | -1.3601E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.6 | mm | 0.122 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 64.7 | mm | 0.259 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 165.1 | mm | 0.66 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints this lens also as Embodiments 6 (Table 7) and 16 (Table 20). Both have A6 =
  -1.0299E-07 at surface 29. In Embodiment 6 A10 is negative, and its exponents have lost their
  minus signs.
