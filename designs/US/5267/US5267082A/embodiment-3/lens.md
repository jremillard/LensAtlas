# Zoom lens of a video camera, 11 elements, 5 to 38.521 mm, f/1.47 to 2.29

- lens: US5267082A/embodiment-3
- source: US5267082A
- example: Embodiment 3
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 5.002 to 38.521
- f_number: 1.47 to 2.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for a video camera, by Matsushita, with an eightfold range and three aspheric
surfaces. The second group moves for zooming and the fourth keeps the picture sharp. Only the front
group differs from embodiment 1: the second concave lens and the lens behind it are not cemented.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d10 | d15 | d17 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 5.002 | 1.47 | 1 | 17.824 | 5.122 | 2 | 6.731924 |
| 2 | infinity | not given | not given | 12.3 | 6.524 | 1.579 | 5.534 | 6.681685 |
| 3 | infinity | 39.326 | 2.29 | 16.312 | 2.512 | 5.122 | 2 | 6.631069 |
| 4 | 1400 | 5 | 1.47 | 1 | 17.824 | 5.102 | 2.02 | 6.732305 |
| 5 | 1400 | not given | not given | 12.7 | 6.124 | 1.258 | 5.864 | 6.653742 |
| 6 | 1400 | 38.521 | 2.29 | 16.312 | 2.512 | 3.922 | 3.2 | 6.623055 |
| 7 | 700 | not given | not given | 1 | 17.824 | 5.083 | 2.039 | 6.73285 |
| 8 | 700 | not given | not given | 13.23 | 5.594 | 0.907 | 6.215 | 6.621973 |
| 9 | 700 | not given | not given | 16.312 | 2.512 | 2.846 | 4.276 | 6.577486 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -96.865 | 2 | 1.60311 / 60.7 | element 1 |
| 2 | 61.868 | 13.42 | air |  |
| 3 | 67.112 | 5 | 1.51633 / 64.1 | element 2 |
| 4 | -67.112 | 0.2 | air |  |
| 5 | 40.95 | 1.2 | 1.80518 / 25.4 | element 3 |
| 6 | 21.095 | 0.04 | air |  |
| 7 | 21.241 | 6.2 | 1.58913 / 61.2 | element 4 |
| 8 | -169.025 | 0.2 | air |  |
| 9 | 16.09 | 2.55 | 1.60311 / 60.7 | element 5 |
| 10 | 28.707 | d10 | air |  |
| 11 | 17.51 | 0.7 | 1.6968 / 55.6 | element 6 |
| 12 | 5.792 | 3.47 | air |  |
| 13 | -7.798 | 0.7 | 1.67003 / 47.2 | element 7 |
| 14 | 7.798 | 2.65 | 1.80518 / 25.5 | element 8 |
| 15 | -340.78 | d15 | air |  |
| 16 | 14.582 | 2.92 | 1.60602 / 57.4 | element 9, asphere |
| 17 | -41.16 | d17 | air | asphere |
| 18 | 29.411 | 0.7 | 1.84666 / 23.9 | element 10 |
| 19 | 9.2 | 4.37 | 1.66547 / 55.2 | element 11 |
| 20 | -17.766 | d20 | air | asphere |
| 21 | infinity | 6.3 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 16 | -0.262041 | 1.20363E-05 | -3.02701E-06 | 3.43684E-09 | -4.80097E-10 | 3.91467E-12 | 1.16381E-13 |
| 17 | -65.528 | 3.50783E-05 | -2.39152E-06 | -1.00707E-08 | -1.60456E-10 | 2.68262E-12 | 8.36613E-14 |
| 20 | -0.0974558 | 1.89064E-05 | 3.52251E-06 | -1.27121E-07 | 2.17729E-09 | -8.10168E-12 | -2.28223E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_4 | focal length | position 4 | 5 | mm | 0.05 | printed | table 7 |
| f_6 | focal length | position 6 | 38.521 | mm | 0.154084 | printed | table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 7 prints only the front group. The rest, from the second group on, and all spaces are those
  of table 1, as the patent says.
- The spaces are those of table 3 (object at infinity, positions 1 to 3), table 4 (object at 1.4 m,
  positions 4 to 6) and table 5 (object at 0.7 m, positions 7 to 9).
- The printed focal lengths belong to the spaces for 1.4 m, as in embodiment 1: there they come out
  to the last digit. For infinity the focal lengths at the ends are calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
