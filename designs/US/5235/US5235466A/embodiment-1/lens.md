# Zoom lens, 10 elements, 6.141 to 60.41 mm, f/1.66 to 2.5

- lens: US5235466A/embodiment-1
- source: US5235466A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.141 to 60.41
- f_number: 1.66 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 10
elements and 4 aspheric surfaces. The focal length is 6.141 to 60.41 mm at f/1.66 to 2.5. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.141 | 1.66 | not given | 1 | 20.353 | 8.217 | 2 | 0.777266 |
| 2 | 28.663 | not given | not given | 14.42 | 6.933 | 3.528 | 6.689 | 0.778512 |
| 3 | 60.411 | 2.5 | not given | 18.699 | 2.654 | 8.217 | 2 | 0.780878 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.204 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 21.203 | 6.6 | 1.58913 / 61.2 | element 2 |
| 3 | -80.781 | 0.15 | air |  |
| 4 | 18.777 | 2.2 | 1.60311 / 60.7 | element 3 |
| 5 | 31.043 | d5 | air |  |
| 6 | 31.043 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 7.732 | 2.8 | air |  |
| 8 | -9.331 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 7.829 | 2.8 | 1.84666 / 23.9 | element 6 |
| 10 | -641.47 | d10 | air |  |
| 11 | 18.662 | 3 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -63.686 | d12 | air | asphere |
| 13 | -15.127 | 0.7 | 1.80518 / 25.4 | element 8 |
| 14 | -348.242 | 0.15 | air |  |
| 15 | 47.924 | 2.4 | 1.51565 / 63.9 | element 9, asphere |
| 16 | -18.252 | 0.15 | air | asphere |
| 17 | 38.878 | 3.6 | 1.48749 / 70.4 | element 10 |
| 18 | -11.603 | d18 | air |  |
| 19 | infinity | 20 | 1.58913 / 61.2 |  |
| 20 | infinity | 3.4 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -0.182753 | -7.71224E-07 | -4.53823E-07 | -7.59748E-09 | -1.10345E-09 | -3.11441E-12 | 2.89657E-13 |
| 12 | 25.0365 | 4.37245E-05 | -6.89727E-07 | -5.99825E-09 | -9.23199E-10 | -1.51937E-11 | 4.96766E-13 |
| 15 | -41.0808 | 4.56805E-05 | 2.86433E-07 | -1.76905E-08 | -1.578E-10 | -1.61784E-11 | 4.47078E-13 |
| 16 | -3.944 | 1.20599E-04 | 2.14525E-06 | -1.15852E-09 | -8.00072E-10 | 5.30929E-12 | 1.27422E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.141 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28.663 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 60.411 | mm | 0.3 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those of Table 3, for an object at infinity. Tables 4 and 5 print them for an
  object 2 m and 1 m in front of surface 1.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
