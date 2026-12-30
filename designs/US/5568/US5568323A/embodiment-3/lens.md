# Zoom lens, 15 elements, 29 to 68 mm, f/2.8

- lens: US5568323A/embodiment-3
- source: US5568323A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 2.8
- half_field_deg: 37.8 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
and one aspheric surface. The focal length is 29 to 68 mm at f/2.8, with a half field of 37.8 to
17.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.8 | 37.8 | 44.65 | 1.87 | 15.58 | 39.870129 |
| 2 | 50 | 2.8 | 23.1 | 13.61 | 12.75 | 7.91 | 47.544091 |
| 3 | 68 | 2.8 | 17.3 | 2.97 | 21.91 | 1.9 | 53.548695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.125 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 30.621 | 0.13 | 1.5201 / 50.8 | element 2 |
| 3 | 28.008 | 10.45 | air | asphere |
| 4 | -894 | 2 | 1.72916 / 54.7 | element 3 |
| 5 | 50.854 | 0.2 | air |  |
| 6 | 43 | 5.5 | 1.84666 / 23.9 | element 4 |
| 7 | 134.343 | d7 | air |  |
| 8 | 3898.795 | 5.35 | 1.7725 / 49.6 | element 5 |
| 9 | -37.77 | 1.5 | 1.71736 / 29.5 | element 6 |
| 10 | -171 | 0.1 | air |  |
| 11 | 35.991 | 1.7 | 1.80518 / 25.4 | element 7 |
| 12 | 23.588 | 8.92 | 1.48749 / 70.2 | element 8 |
| 13 | 208.36 | 0.1 | air |  |
| 14 | 47 | 4.46 | 1.7725 / 49.6 | element 9 |
| 15 | 365.98 | d15 | air |  |
| 16 | infinity | 1.68 | air | stop in the patent, stop |
| 17 | -762 | 3.59 | 1.84666 / 23.9 | 16 in the patent, element 10 |
| 18 | -35.114 | 1.5 | 1.744 / 44.8 | 17 in the patent, element 11 |
| 19 | 66.339 | 3 | air | 18 in the patent |
| 20 | -37.256 | 1.79 | 1.8061 / 40.9 | 19 in the patent, element 12 |
| 21 | -62.13 | d21 | air | 20 in the patent |
| 22 | -107.048 | 5.04 | 1.5924 / 68.3 | 21 in the patent, element 13 |
| 23 | -26.608 | 0.1 | air | 22 in the patent |
| 24 | 57.346 | 4.07 | 1.5924 / 68.3 | 23 in the patent, element 14 |
| 25 | -101.4 | 2.47 | air | 24 in the patent |
| 26 | -28.799 | 1.5 | 1.7552 / 27.5 | 25 in the patent, element 15 |
| 27 | -112.103 | d27 | air | 26 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.1 | 3.2045E-06 | 3.4954E-10 | 2.0117E-12 | 2.7659E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.87 | mm | 0.159 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
