# Zoom lens, 10 elements, 28.9 to 68.25 mm

- lens: US4726666A/embodiment-12
- source: US4726666A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 68.25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 10
elements and 2 aspheric surfaces. The focal length is 28.9 to 68.25 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.9 | not given | not given | 36.73 | 39.255343 |
| 2 | 44.37 | not given | not given | 15 | 50.942068 |
| 3 | 68.25 | not given | not given | 0.8 | 68.974415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.447 | 5.5 | 1.65844 / 50.9 | element 1 |
| 2 | 313.607 | 0.2 | air |  |
| 3 | 135.143 | 1.5 | 1.834 / 37.2 | element 2 |
| 4 | 23.073 | 6.6 | air |  |
| 5 | -5389.69 | 1.4 | 1.7725 / 49.6 | element 3 |
| 6 | 32.778 | 4.74 | air |  |
| 7 | 36.079 | 4 | 1.80518 / 25.4 | element 4 |
| 8 | 163.152 | d8 | air |  |
| 9 | 31.24 | 3.4 | 1.6968 / 55.5 | element 5 |
| 10 | 222.371 | 2.3 | air |  |
| 11 | 25.845 | 3.4 | 1.60311 / 60.7 | element 6 |
| 12 | 51.872 | 0.2 | air |  |
| 13 | 22.204 | 3.4 | 1.60311 / 60.7 | element 7 |
| 14 | 35.317 | 1 | air |  |
| 15 | 148.101 | 4 | 1.84666 / 23.8 | element 8 |
| 16 | 17.158 | 3 | air |  |
| 17 | -96.983 | 1 | 1.834 / 37.2 | element 9 |
| 18 | 177.227 | 0.2 | air |  |
| 19 | 35.328 | 3 | 1.60717 / 40.3 | element 10, asphere |
| 20 | -34.737 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | -4.02375 | -8.33622E-08 | 1.78174E-09 | 1.71693E-10 | -7.93662E-14 | -9.55653E-14 |
| 20 | -3.02216 | 7.23038E-07 | 3.88756E-08 | 3.23266E-10 | -2.32983E-13 | -6.93752E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.26 | mm | 0.157 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 44.37 | mm | 0.177 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.95 | mm | 0.204 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.99 | mm | 0.276 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
