# Zoom lens, 7 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-24
- source: US5157550A
- example: Embodiment 24, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.7 to 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7 elements
and 2 aspheric surfaces. The focal length is 7 to 21 mm at f/2.8, with a half field of 30.7 to 10.45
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.7 | 28.945 | 0.8 | 1 | 13.640199 |
| 2 | 12 | 2.8 | not given | 14.886 | 6.834 | 9.025 | 13.640158 |
| 3 | 21 | 2.8 | 10.45 | 6.417 | 0.8 | 23.528 | 13.640231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.1643 | 5.4 | 1.72825 / 28.46 | element 1, asphere |
| 2 | -18.9847 | 1.354 | 1.72916 / 54.68 | element 2 |
| 3 | 14.4361 | d3 | air |  |
| 4 | 23.7197 | 5 | 1.72916 / 54.68 | element 3 |
| 5 | -20.9506 | 1 | 1.80518 / 25.43 | element 4 |
| 6 | -2794.8349 | d6 | air |  |
| 7 | 41.554 | 3.2 | 1.6779 / 55.33 | element 5 |
| 8 | -57.797 | d8 | air |  |
| 9 | infinity | 4.5548 | air | stop |
| 10 | -4.0736 | 0.8 | 1.7847 / 26.22 | element 6 |
| 11 | -7.8349 | 0.5306 | air |  |
| 12 | -17.6719 | 1.9 | 1.7859 / 44.18 | element 7 |
| 13 | -5.3395 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.6146E-06 | 8.9973E-08 | -4.1081E-10 |
| 13 | 0 | 3.6158E-04 | 1.0982E-05 | 5.9604E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 24 in text.md |
| ih_1 | image height of the chief ray, magnitude | 30.7 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
