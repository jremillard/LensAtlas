# Zoom lens, 16 elements, 18.5 to 80 mm, f/4

- lens: US9904044B2/embodiment-1
- source: US9904044B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 80
- f_number: 4
- half_field_deg: 38.66 to 10.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 16 elements and 3 aspheric surfaces. The focal length is 18.5 to 80 mm
at f/4, with a half field of 38.66 to 10.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, not marked in this table. Surfaces 12 and 18 are plane surfaces in air. The first
  is taken as the stop, as in the other embodiments of the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d18 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 4 | 38.66 | 58.51 | 0.64 | 0.4 | 17.21 | 0.5 | 43.570323 |
| 2 | 30 | 4 | 26.26 | 29.34 | 16.69 | 13.52 | 15.02 | 2.68 | 43.578597 |
| 3 | 80 | 4 | 10.48 | 1.77 | 5.01 | 52.78 | 0.23 | 17.48 | 43.5682 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.541 | 2 | 1.51633 / 64.14 | element 1, asphere |
| 2 | 27.668 | 29.11 | air |  |
| 3 | -106.43 | 2.21 | 1.8 / 29.84 | element 2 |
| 4 | 61.512 | 3.3 | air |  |
| 5 | 69.81 | 4.46 | 1.84666 / 23.78 | element 3 |
| 6 | 1314.349 | d6 | air |  |
| 7 | 62.618 | 1.5 | 1.8 / 29.84 | element 4 |
| 8 | 34.394 | 7.04 | 1.563839 / 60.67 | element 5 |
| 9 | -104.184 | d9 | air |  |
| 10 | 77.774 | 5.13 | 1.43875 / 94.93 | element 6, asphere |
| 11 | -75.732 | d11 | air | asphere |
| 12 | infinity | 1.84 | air |  |
| 13 | -43.859 | 1 | 1.603112 / 60.64 | element 7 |
| 14 | 26.489 | 2.68 | 1.784696 / 26.29 | element 8 |
| 15 | 522.448 | 1.05 | air |  |
| 16 | -70.742 | 1 | 1.696797 / 55.53 | element 9 |
| 17 | 65.636 | 2.64 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 81.328 | 8.34 | 1.53775 / 74.7 | element 10 |
| 20 | -19.512 | 1 | 1.567322 / 42.8 | element 11 |
| 21 | -44.224 | d21 | air |  |
| 22 | 52.647 | 1 | 1.517417 / 52.43 | element 12 |
| 23 | 22.309 | 5.93 | 1.6779 / 55.34 | element 13 |
| 24 | -316.191 | 0.47 | air |  |
| 25 | 61.102 | 1.42 | 1.762001 / 40.1 | element 14 |
| 26 | 21.416 | 3.78 | air |  |
| 27 | 23.336 | 8.4 | 1.43875 / 94.93 | element 15 |
| 28 | -28.213 | 1 | 1.834807 / 42.71 | element 16 |
| 29 | -201.209 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 3.48534 | 1.7164E-06 | 8.41226E-11 | -2.56285E-13 | 2.79463E-16 | -4.19689E-20 |
| 10 | -7.08167 | -6.61607E-07 | 2.90014E-09 | -4.66899E-11 | 2.03286E-13 | -3.43592E-16 |
| 11 | 1.64127 | -1.04152E-06 | 2.33336E-09 | -3.26813E-11 | 1.53684E-13 | -2.80962E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.55 | mm | 0.174 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.55 | mm | 0.174 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.55 | mm | 0.174 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
