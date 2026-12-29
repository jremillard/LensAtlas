# Zoom lens, 11 elements, 37.2 to 25.4 mm, f/3

- lens: US6014267A/embodiment-5
- source: US6014267A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.2 to 25.4
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Variable magnification optical system". It has 11
elements and 2 aspheric surfaces. The focal length is 37.2 to 25.4 mm at f/3. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 37.2 | 3 | not given | 2 | 12.469 | 9.619 | 0.000317 |
| 2 | 31 | 3.006 | not given | 35.947 | 7.251 | 6.749 | 0.000458 |
| 3 | 25.4 | 3 | not given | 80.115 | 3 | 4.289 | 0.000408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -166.591 | 4 | 1.62041 / 60.29 | element 1 |
| 2 | 28.156 | 8 | air |  |
| 3 | 76.966 | 3 | 1.493 / 58.34 | element 2 |
| 4 | 44.632 | 16 | air | asphere |
| 5 | 161.635 | 7.5 | 1.60311 / 60.74 | element 3 |
| 6 | -73.69 | d6 | air |  |
| 7 | 366.056 | 3.2 | 1.80518 / 25.46 | element 4 |
| 8 | 75.337 | 7 | 1.713 / 53.93 | element 5 |
| 9 | -102.345 | 0.3 | air |  |
| 10 | 110.516 | 4.5 | 1.6968 / 56.47 | element 6 |
| 11 | 211.819 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -54.292 | 3 | 1.7725 / 49.62 | element 7 |
| 14 | 62.156 | 6.5 | 1.80741 / 31.59 | element 8 |
| 15 | -70.275 | 38 | air |  |
| 16 | -178.28 | 3.5 | 1.84666 / 23.82 | element 9 |
| 17 | 58.354 | 3.8 | air |  |
| 18 | 99.748 | 7.5 | 1.493 / 58.34 | element 10 |
| 19 | -73.718 | 0.3 | air | asphere |
| 20 | 96.26 | 14 | 1.4931 / 83.58 | element 11 |
| 21 | -37.998 | d21 | air |  |
| 22 | infinity | 73 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.4195E-06 | -4.1243E-09 | 4.4601E-12 | -1.6665E-14 |
| 19 | 0 | 3.698E-06 | 3.7995E-09 | -4.7802E-12 | 7.5169E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.2 | mm | 0.149 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 25.4 | mm | 0.102 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
