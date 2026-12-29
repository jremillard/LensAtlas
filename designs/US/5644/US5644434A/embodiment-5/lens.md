# Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.86

- lens: US5644434A/embodiment-5
- source: US5644434A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 56
- f_number: 3.62 to 5.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 28.7 to 56 mm at f/3.62 to 5.86. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.62 | not given | 18 | 10.424 | 9.926065 |
| 2 | 40 | 4.68 | not given | 11.058 | 5.585 | 21.85841 |
| 3 | 56 | 5.86 | not given | 1.708 | 3.6 | 32.70613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -618.001 | 1 | 1.801 / 46.54 | element 1 |
| 2 | 17.744 | 1.131 | air |  |
| 3 | 18.554 | 5 | 1.8075 / 35.43 | element 2 |
| 4 | 59.284 | d4 | air |  |
| 5 | 9.344 | 5 | 1.48749 / 70.44 | element 3 |
| 6 | -24.196 | 0.627 | air |  |
| 7 | -11.287 | 2.8 | 1.7552 / 27.51 | element 4, asphere |
| 8 | -19.945 | d8 | air | asphere |
| 9 | -21.636 | 3.35 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -14.695 | 3.8 | air |  |
| 11 | -9.176 | 1 | 1.51823 / 58.96 | element 6 |
| 12 | -36.766 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 3.7145E-04 | 0 | 1.6937E-06 | 0 | -1.5777E-08 | 0 |
| 8 | 0 | 0 | 3.9854E-04 | 0 | 2.4461E-06 | 0 | 1.9043E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 2.7673E-05 | -1.9534E-06 | -1.2079E-07 | -2.3385E-08 | 3.4891E-08 | -2.6295E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 7 | -1.3227E-10 | 0 | 0 |
| 8 | 1.0309E-10 | 0 | 0 |
| 9 | -9.9229E-12 | -3.7901E-13 | 1.041E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
