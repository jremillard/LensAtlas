# Zoom lens, 9 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-20
- source: US5157550A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.95 to 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 7 to 21 mm at f/2.8, with a half field of 30.95 to
10.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.95 | 31.06 | 0.6 | 1 | 14.853664 |
| 2 | 12 | 2.8 | not given | 12.586 | 11.469 | 8.606 | 14.85336 |
| 3 | 21 | 2.8 | 10.45 | 2.4 | 8.654 | 21.605 | 14.853919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.566 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 21.0144 | 1.9 | air |  |
| 3 | 52.6896 | 5 | 1.80518 / 25.43 | element 2 |
| 4 | -26.9346 | 1.2 | 1.7725 / 49.66 | element 3 |
| 5 | 18.3715 | d5 | air | asphere |
| 6 | 30.3953 | 3.8 | 1.72916 / 54.68 | element 4 |
| 7 | -39.8855 | 1 | 1.80518 / 25.43 | element 5 |
| 8 | 294.7054 | d8 | air |  |
| 9 | 31.1464 | 5.2 | 1.72916 / 54.68 | element 6 |
| 10 | -18.5539 | 1 | 1.80518 / 25.43 | element 7 |
| 11 | -41.5452 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -6.1842 | 1 | 1.72342 / 37.95 | element 8 |
| 14 | -13.3193 | 0.2 | air |  |
| 15 | -28.379 | 2.8 | 1.72916 / 54.68 | element 9 |
| 16 | -7.0616 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -8.2839E-06 | -6.4078E-09 |
| 16 | 0 | 2.4487E-04 | 4.1822E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 20 in text.md |
| ih_1 | image height of the chief ray, magnitude | 30.95 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
