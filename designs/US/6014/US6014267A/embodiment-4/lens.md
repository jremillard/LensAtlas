# Zoom lens, 11 elements, 37.2 to 25.4 mm, f/3

- lens: US6014267A/embodiment-4
- source: US6014267A
- example: Embodiment 4, in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 37.2 | 3 | not given | 2 | 26.366 | -0.000716 |
| 2 | 31 | 3 | not given | 24.439 | 14.089 | -0.000703 |
| 3 | 25.4 | 3 | not given | 54.122 | 3 | -0.000665 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -122.391 | 4 | 1.62041 / 60.29 | element 1 |
| 2 | 28.587 | 8 | air |  |
| 3 | 79.819 | 3 | 1.493 / 58.34 | element 2 |
| 4 | 44.75 | 16 | air | asphere |
| 5 | 284.527 | 7.5 | 1.60311 / 60.74 | element 3 |
| 6 | -59.73 | d6 | air |  |
| 7 | -1012.258 | 3.2 | 1.80518 / 25.46 | element 4 |
| 8 | 102.609 | 7 | 1.713 / 53.93 | element 5 |
| 9 | -148.786 | 0.3 | air |  |
| 10 | 100.07 | 4.5 | 1.6968 / 56.47 | element 6 |
| 11 | -805.309 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -62.697 | 3 | 1.7725 / 49.62 | element 7 |
| 14 | 36.443 | 6.5 | 1.80741 / 31.59 | element 8 |
| 15 | -118.994 | 38 | air |  |
| 16 | -2257.387 | 3.5 | 1.84666 / 23.82 | element 9 |
| 17 | 46.047 | 3.8 | air |  |
| 18 | 93.18 | 7.5 | 1.493 / 58.34 | element 10 |
| 19 | -78.917 | 0.3 | air | asphere |
| 20 | 76.222 | 14 | 1.4931 / 83.58 | element 11 |
| 21 | -38.531 | 11.396 | air |  |
| 22 | infinity | 73 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -9.6238E-06 | -4.0048E-09 | 7.4716E-12 | -1.9054E-14 |
| 19 | 0 | 2.3817E-06 | 3.7614E-09 | -5.6197E-12 | 8.1501E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.2 | mm | 0.149 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 25.4 | mm | 0.102 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
