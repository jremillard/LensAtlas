# Zoom lens, 6 elements, 28.7 to 56 mm, f/3.62 to 5.73

- lens: US5644434A/embodiment-4
- source: US5644434A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 56
- f_number: 3.62 to 5.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 28.7 to 56 mm at f/3.62 to 5.73. The table gives 3 positions.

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
| 1 | 28.7 | 3.62 | not given | 17.5 | 9.121 | 11.524876 |
| 2 | 40 | 4.62 | not given | 10.509 | 4.785 | 23.001613 |
| 3 | 56 | 5.73 | not given | 1.719 | 3.6 | 32.484242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -618.001 | 1 | 1.6968 / 55.43 | element 1 |
| 2 | 16.252 | 1.131 | air |  |
| 3 | 17.351 | 4.8 | 1.807 / 39.79 | element 2 |
| 4 | 37.507 | d4 | air |  |
| 5 | 9.142 | 5.021 | 1.48749 / 70.44 | element 3 |
| 6 | -21.772 | 0.627 | air |  |
| 7 | -10.701 | 3.322 | 1.70055 / 30.11 | element 4, asphere |
| 8 | -20.177 | d8 | air | asphere |
| 9 | -30.594 | 3.35 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -19.086 | 3.733 | air |  |
| 11 | -10.127 | 1 | 1.51602 / 56.77 | element 6 |
| 12 | -40.844 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 3.6203E-04 | 0 | 1.5224E-06 | 0 | -1.374E-08 | 0 |
| 8 | 0 | 0 | 4.0479E-04 | 0 | 2.4775E-06 | 0 | 1.8262E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 4.0187E-05 | -2.5207E-06 | -1.4776E-07 | -2.6686E-08 | 3.1615E-08 | -2.6931E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 7 | -1.0641E-10 | 0 | 0 |
| 8 | 9.9273E-11 | 0 | 0 |
| 9 | -2.753E-11 | -3.9628E-13 | 1.0466E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
