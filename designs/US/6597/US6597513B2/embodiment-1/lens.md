# Zoom lens, 7 elements, 8 to 31 mm, f/2.4 to 5.6

- lens: US6597513B2/embodiment-1
- source: US6597513B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 31
- f_number: 2.4 to 5.6
- half_field_deg: 31.8 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 8 to 31 mm at f/2.4 to 5.6, with a half field of 31.8 to 8.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2.4 | 31.8 | 22.03 | 5.21 | 4.62 | -0.004988 |
| 2 | 18 | 3.8 | 14.6 | 6.56 | 16.24 | 3.63 | -0.028381 |
| 3 | 31 | 5.6 | 8.7 | 1.3 | 28.87 | 2.49 | -0.053811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.97 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 9.288 | 2.75 | air |  |
| 3 | -37.731 | 0.9 | 1.834 / 37.2 | element 2 |
| 4 | 37.731 | 0.96 | air |  |
| 5 | 18.441 | 2.1 | 1.84666 / 23.8 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 0.7 | air | stop in the patent, stop |
| 8 | 9.226 | 2.82 | 1.58913 / 61.2 | 7 in the patent, element 4, asphere |
| 9 | -23.379 | 0.27 | air | 8 in the patent, asphere |
| 10 | 21.896 | 2.95 | 1.804 / 46.6 | 9 in the patent, element 5 |
| 11 | -9.473 | 2.18 | 1.6727 / 32.1 | 10 in the patent, element 6 |
| 12 | 5.443 | d12 | air | 11 in the patent |
| 13 | 59.247 | 2.6 | 1.58913 / 61.2 | 12 in the patent, element 7, asphere |
| 14 | -18.257 | d14 | air | 13 in the patent, asphere |
| 15 | infinity | 2.7 | 1.51633 / 64.1 | 14 in the patent |
| 16 | infinity | d16 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.9897E-04 | -1.1901E-06 | 0 |
| 9 | 0 | 1.5702E-04 | 0 | 0 |
| 13 | 0 | 2.0655E-04 | -3.8057E-06 | 8.0815E-09 |
| 14 | 0 | 3E-04 | -5E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
