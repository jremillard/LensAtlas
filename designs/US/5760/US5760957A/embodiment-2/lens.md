# Zoom lens, 13 elements, 9.53 to 53.07 mm, f/1.28 to 1.41

- lens: US5760957A/embodiment-2
- source: US5760957A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.53 to 53.07
- f_number: 1.28 to 1.41
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens having the vibration-reduction
function". It has 13 elements with spherical surfaces only. The focal length is 9.53 to 53.07 mm at
f/1.28 to 1.41, with a half field of 24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 9.53 | 1.28 | 24.3 | 1.8 | 28.89 | 1.9 | 8.780659 |
| 2 | 53.07 | 1.41 | not given | 27.72 | 3.58 | 1.64 | 8.735662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.572 | 1.773 | 1.80575 / 25.46 | element 1 |
| 2 | 41.943 | 0.421 | air |  |
| 3 | 45.154 | 6.359 | 1.58867 / 61.24 | element 2 |
| 4 | -1744.713 | 0.101 | air |  |
| 5 | 35.989 | 6.007 | 1.58876 / 61.24 | element 3 |
| 6 | 340.671 | d6 | air |  |
| 7 | 113.711 | 0.927 | 1.58946 / 61.24 | element 4 |
| 8 | 13.304 | 4.59 | air |  |
| 9 | -20.221 | 0.992 | 1.69689 / 48.5 | element 5 |
| 10 | 17.723 | 2.989 | 1.80546 / 25.46 | element 6 |
| 11 | 450.398 | d11 | air |  |
| 12 | -21.232 | 0.948 | 1.60312 / 38.02 | element 7 |
| 13 | -70.944 | d13 | air |  |
| 14 | 113.777 | 3.927 | 1.71292 / 53.93 | element 8 |
| 15 | -26.415 | 4.985 | air |  |
| 16 | 34.378 | 3.936 | 1.71272 / 44.87 | element 9 |
| 17 | -55.061 | 1.364 | air |  |
| 18 | -23.07 | 1.02 | 1.8052 / 25.46 | element 10 |
| 19 | -169.207 | 13.23 | air |  |
| 20 | 77.934 | 3.785 | 1.51679 / 64.14 | element 11 |
| 21 | -27.003 | 0.28 | air |  |
| 22 | 24.624 | 4.996 | 1.51695 / 64.14 | element 12 |
| 23 | -38.639 | 1.85 | air |  |
| 24 | -23.493 | 1.035 | 1.84692 / 25.46 | element 13 |
| 25 | -61.252 | 0.92 | air |  |
| 26 | infinity | 1.352 | 1.5444 / 70.7 |  |
| 27 | infinity | 1.646 | 1.5168 / 64.1 |  |
| 28 | infinity | 0.527 | 1.5444 / 70.7 |  |
| 29 | infinity | 2.638 | 1.5444 / 70.7 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.53 | mm | 0.0381 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.78 | mm | 0.0351 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 53.07 | mm | 0.212 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.735 | mm | 0.0349 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
