# Zoom lens, 11 elements, 5.202 to 40.062 mm, f/1.47 to 2.29

- lens: US5267082A/embodiment-1
- source: US5267082A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: infinity
- focal_length_mm: 5.202 to 40.062
- f_number: 1.47 to 2.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 11
elements and 3 aspheric surfaces. The focal length is 5.202 to 40.062 mm at f/1.47 to 2.29. The
table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d9 | d14 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 5.202 | 1.47 | 1 | 17.824 | 5.122 | 2 | 6.732028 |
| 2 | infinity | not given | not given | 12.3 | 6.524 | 1.579 | 5.534 | 6.68334 |
| 3 | infinity | 40.898 | 2.29 | 16.312 | 2.512 | 5.122 | 2 | 6.637521 |
| 4 | 1400 | 5.2 | 1.47 | 1 | 17.824 | 5.102 | 2.02 | 6.733865 |
| 5 | 1400 | not given | not given | 12.7 | 6.124 | 1.258 | 5.864 | 6.680713 |
| 6 | 1400 | 40.062 | 2.29 | 16.312 | 2.512 | 3.922 | 3.2 | 6.711935 |
| 7 | 700 | not given | not given | 1 | 17.824 | 5.083 | 2.039 | 6.735853 |
| 8 | 700 | not given | not given | 13.23 | 5.594 | 0.907 | 6.215 | 6.68102 |
| 9 | 700 | not given | not given | 16.312 | 2.512 | 2.846 | 4.276 | 6.737672 |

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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 15 | -0.262041 | 1.20363E-05 | -3.02701E-06 | 3.43684E-09 | -4.80097E-10 | 3.91467E-12 | 1.16381E-13 |
| 16 | -65.528 | 3.50783E-05 | -2.39152E-06 | -1.00707E-08 | -1.60456E-10 | 2.68262E-12 | 8.36613E-14 |
| 19 | -0.0974558 | 1.89064E-05 | 3.52251E-06 | -1.27121E-07 | 2.17729E-09 | -8.10168E-12 | -2.28223E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | focal length | position 4 | 5.2 | mm | 0.05 | printed | lens table of Embodiment 1 in text.md |
| f_6 | focal length | position 6 | 40.062 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces are those of table 3 (object at infinity, positions 1 to 3), table 4 (object at 1.4 m,
  positions 4 to 6) and table 5 (object at 0.7 m, positions 7 to 9).
- Tables 3 to 5 print focal lengths that are 1.174 times those of the lens as printed (6.110, 24.311
  and 47.991 mm in table 3). The focal lengths of table 1, 5.200 and 40.062 mm, belong to the spaces
  for 1.4 m. For infinity the focal lengths at the ends are calculated from the table.
- The formula of the aspheres is a picture in the text. Rays come together only if D to I belong to
  the powers 4 to 14 and K is the conic constant itself.
