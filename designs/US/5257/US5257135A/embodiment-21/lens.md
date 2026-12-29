# Zoom lens, 7 elements, 28.8 to 68.5 mm, f/4.6 to 5.83

- lens: US5257135A/embodiment-21
- source: US5257135A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.5
- f_number: 4.6 to 5.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 10 aspheric surfaces. The focal length is 28.8 to 68.5 mm at f/4.6 to 5.83. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 1 | 15.274 | 7 | 37.275203 |
| 2 | 44 | 5.2 | not given | 9.53 | 7.322 | 4 | 45.066427 |
| 3 | 68.5 | 5.83 | not given | 17.371 | 1.499 | 1 | 56.274566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.287 | 2 | 1.80741 / 31.59 | element 1, asphere |
| 2 | 58.818 | 1.2 | air | asphere |
| 3 | 29.916 | 6 | 1.691 / 54.75 | element 2, asphere |
| 4 | 158.683 | d4 | air | asphere |
| 5 | 186.126 | 1.7 | 1.72 / 54.71 | element 3, asphere |
| 6 | 12.071 | 5.3 | air |  |
| 7 | 25.724 | 2.9 | 1.70055 / 27.58 | element 4, asphere |
| 8 | 55.208 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 16.247 | 4.5 | 1.6968 / 56.47 | element 5, asphere |
| 11 | -30 | 0.25 | air |  |
| 12 | -25 | 1.3 | 1.70055 / 30.11 | element 6 |
| 13 | -335.105 | 5.3 | air |  |
| 14 | -55.479 | 4 | 1.84666 / 23.82 | element 7, asphere |
| 15 | -115.388 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -2.4097E-06 | -3.6614E-09 | -2.1252E-11 | -1.7733E-12 | 3.4899E-15 |
| 2 | 0 | -2.3456E-07 | -1.0141E-08 | 3.4769E-12 | -1.7733E-12 | 3.4899E-15 |
| 3 | 0 | -2.4097E-06 | -3.6614E-09 | -2.1252E-11 | -1.7733E-12 | 3.4899E-15 |
| 4 | 0 | -6.7758E-07 | 9.5443E-09 | -1.7914E-11 | -1.7733E-12 | 3.4899E-15 |
| 5 | 0 | 1.8741E-05 | -1.4929E-07 | 5.1558E-10 | -1.7733E-12 | 3.4899E-15 |
| 7 | 0 | -4.0388E-05 | 1.5626E-07 | 1.168E-09 | -7.7077E-12 | 0 |
| 8 | 0 | -5.8961E-05 | 1.0863E-07 | -1.4602E-09 | -2.6664E-12 | 0 |
| 10 | 0 | 2.9501E-07 | 1.2667E-07 | -2.8963E-09 | 2.5035E-11 | 0 |
| 14 | 0 | 5.1316E-05 | -7.3616E-08 | -1.8229E-09 | 0 | 0 |
| 15 | 0 | 1.1004E-04 | 1.9278E-07 | 2.2629E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 44 | mm | 0.176 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 68.5 | mm | 0.274 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
