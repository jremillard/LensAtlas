# Zoom lens, 7 elements, 6 to 18 mm, f/2.8

- lens: US5157550A/embodiment-19
- source: US5157550A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 18
- f_number: 2.8
- half_field_deg: 34.15 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 6 to 18 mm at f/2.8, with a half field of 34.15 to 12.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 34.15 | 33.926 | 0.8 | 1 | 3.351 | 13.66159 |
| 2 | 11 | 2.8 | not given | 12.562 | 11.082 | 8.38 | 1.502 | 15.510768 |
| 3 | 18 | 2.8 | 12.2 | 8.51 | 1 | 17.391 | 1.925 | 15.087991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.8232 | 5 | 1.72825 / 28.46 | element 1, asphere |
| 2 | -45.6696 | 1.354 | 1.72916 / 54.68 | element 2 |
| 3 | 9.6789 | d3 | air |  |
| 4 | 26.1667 | 4 | 1.72916 / 54.68 | element 3 |
| 5 | -24.6812 | 1 | 1.80518 / 25.43 | element 4 |
| 6 | 196.1382 | d6 | air |  |
| 7 | 41.2393 | 3 | 1.6779 / 55.33 | element 5 |
| 8 | -26.081 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -5.785 | 0.8166 | 1.7847 / 26.22 | element 6 |
| 11 | -8.9533 | 0.7144 | air |  |
| 12 | -20.5891 | 1.5 | 1.7859 / 44.18 | element 7 |
| 13 | -7.7818 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.0863E-05 | 2.8936E-08 | -3.9525E-11 |
| 13 | 0 | 1.2919E-04 | -1.1835E-06 | 2.0066E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.15 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
