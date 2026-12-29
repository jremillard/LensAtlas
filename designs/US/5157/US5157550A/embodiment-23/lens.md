# Zoom lens, 9 elements, 7 to 21 mm, f/2

- lens: US5157550A/embodiment-23
- source: US5157550A
- example: Embodiment 23, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2
- half_field_deg: 30.7 to 10.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 7 to 21 mm at f/2, with a half field of 30.7 to 10.3
degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2 | 30.7 | 22.761 | 3.926 | 0.8 | 11.791187 |
| 2 | 12 | 2 | not given | 7.905 | 9.51 | 10.072 | 11.791222 |
| 3 | 21 | 2 | 10.3 | 0.8 | 2.159 | 24.528 | 11.791183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.9638 | 1.2084 | 1.6968 / 56.49 | element 1 |
| 2 | 11.8087 | 3.8 | air | asphere |
| 3 | -21.1186 | 1.2297 | 1.6968 / 56.49 | element 2 |
| 4 | -1339.3852 | 1.0001 | air |  |
| 5 | -258.5732 | 1.8669 | 1.80518 / 25.43 | element 3 |
| 6 | -32.8734 | d6 | air |  |
| 7 | 38.607 | 2.822 | 1.72916 / 54.68 | element 4 |
| 8 | -230.6438 | d8 | air |  |
| 9 | 24.8829 | 1.1163 | 1.80518 / 25.43 | element 5 |
| 10 | 12.2105 | 6 | 1.6968 / 56.49 | element 6 |
| 11 | -74.563 | d11 | air |  |
| 12 | infinity | 2.8 | air | stop |
| 13 | -5.3756 | 1.3696 | 1.72916 / 54.68 | element 7 |
| 14 | -6.2765 | 3.7 | air |  |
| 15 | 11.3897 | 0.8 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 5.6137 | 0.8 | air |  |
| 17 | 8.3643 | 2.2 | 1.7725 / 49.66 | element 9 |
| 18 | -43.9605 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.2509E-05 | -2.6444E-07 | -2.5545E-09 |
| 15 | 0 | 3.1173E-04 | 9.0524E-06 | 1.506E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |
| ih_1 | image height of the chief ray, magnitude | 30.7 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
