# Zoom lens, 11 elements, 5.2 to 40.062 mm, f/3.44

- lens: US5267082A/embodiment-1
- source: US5267082A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.2 to 40.062
- f_number: 3.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 11
elements and 3 aspheric surfaces. The focal length is 5.2 to 40.062 mm at f/3.44. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 3.43684 | not given | 1 | 17.824 | 5.102 | 2.02 | 6.714901 |
| 2 | 40.062 | 3.43684 | not given | 16.312 | 2.512 | 3.922 | 3.2 | 5.610272 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -438.717 | 2 | 1.60311 / 60.7 | element 1 |
| 2 | 40.135 | 9.8 | air |  |
| 3 | 49.581 | 4.3 | 1.51633 / 64.1 | element 2 |
| 4 | -139.707 | 0.2 | air |  |
| 5 | 41.629 | 0.9 | 1.80518 / 25.4 | element 3 |
| 6 | 21.035 | 5.85 | 1.58913 / 61.2 | element 4 |
| 7 | -92.085 | 0.15 | air |  |
| 8 | 16.09 | 2.55 | 1.60311 / 60.7 | element 5 |
| 9 | 28.707 | d9 | air |  |
| 10 | 17.51 | 0.7 | 1.6968 / 55.6 | element 6 |
| 11 | 5.792 | 3.47 | air |  |
| 12 | -7.798 | 0.7 | 1.67003 / 47.2 | element 7 |
| 13 | 7.798 | 2.65 | 1.80518 / 25.5 | element 8 |
| 14 | -340.78 | d14 | air |  |
| 15 | 14.582 | 2.92 | 1.60602 / 57.4 | element 9, asphere |
| 16 | -41.16 | d16 | air | asphere |
| 17 | 29.411 | 0.7 | 1.84666 / 23.9 | element 10 |
| 18 | 9.2 | 4.37 | 1.66547 / 55.2 | element 11 |
| 19 | -17.766 | d19 | air | asphere |
| 20 | infinity | 6.3 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.262041 | -3.02701E-06 | 3.43684E-09 | -4.80097E-10 | 3.91467E-12 |
| 16 | -66.528 | -2.39152E-06 | -1.00707E-08 | -1.60456E-10 | 2.68262E-12 |
| 19 | -1.262041 | 3.52251E-06 | -1.27121E-07 | 2.17729E-09 | -8.10168E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 40.062 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
