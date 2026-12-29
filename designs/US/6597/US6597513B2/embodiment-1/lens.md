# Zoom lens, 7 elements, 8 to 24 mm, f/2.7 to 5.3

- lens: US6597513B2/embodiment-1
- source: US6597513B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 24
- f_number: 2.7 to 5.3
- half_field_deg: 31.6 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 8 to 24 mm at f/2.7 to 5.3, with a half field of 31.6 to 11.2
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
| 1 | 8 | 2.7 | 31.6 | 17.01 | 4.02 | 5.47 | 0.004797 |
| 2 | 13.5 | 3.6 | 19.3 | 7.85 | 10.94 | 4.42 | -0.006271 |
| 3 | 24 | 5.3 | 11.2 | 1.87 | 22.08 | 2.72 | -0.00361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.776 | 0.9 | 1.883 / 40.8 | element 1 |
| 2 | 8.95 | 2.24 | air |  |
| 3 | -51.45 | 0.9 | 1.834 / 37.2 | element 2 |
| 4 | 27.528 | 0.84 | air |  |
| 5 | 15.465 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 213.349 | d6 | air |  |
| 7 | infinity | 1 | air | stop in the patent, stop |
| 8 | 7.607 | 2.82 | 1.58913 / 61.2 | 7 in the patent, element 4, asphere |
| 9 | -23.232 | 0.2 | air | 8 in the patent, asphere |
| 10 | 17.477 | 2.6 | 1.804 / 46.6 | 9 in the patent, element 5 |
| 11 | -9.499 | 1.02 | 1.6727 / 32.1 | 10 in the patent, element 6 |
| 12 | 4.856 | d12 | air | 11 in the patent |
| 13 | 68.003 | 2.63 | 1.58913 / 61.2 | 12 in the patent, element 7, asphere |
| 14 | -19.347 | d14 | air | 13 in the patent, asphere |
| 15 | infinity | 2.7 | 1.51633 / 64.1 | 14 in the patent |
| 16 | infinity | d16 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -3.0077E-04 | -2.6537E-06 | 0 |
| 9 | 0 | 2.3133E-04 | 0 | 0 |
| 13 | 0 | 2.251E-04 | -3.4352E-06 | 2.0734E-09 |
| 14 | 0 | 3E-04 | -5.1E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
