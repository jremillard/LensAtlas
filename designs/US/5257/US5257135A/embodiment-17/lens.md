# Zoom lens, 7 elements, 28.8 to 82.5 mm, f/4.6 to 5.83

- lens: US5257135A/embodiment-17
- source: US5257135A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.6 to 5.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 10 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.6 to 5.83. The table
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 1 | 27.031 | 38.051298 |
| 2 | 48 | 5.2 | not given | 8.945 | 12.157 | 48.626316 |
| 3 | 82.5 | 5.83 | not given | 20.204 | 1.5 | 62.586237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.02 | 2 | 1.77551 / 37.9 | element 1, asphere |
| 2 | 38.391 | 1 | air | asphere |
| 3 | 27.207 | 5.5 | 1.6425 / 58.04 | element 2, asphere |
| 4 | 129.682 | d4 | air | asphere |
| 5 | 133.378 | 1.7 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 12.949 | 5.3 | air |  |
| 7 | 27.498 | 2.9 | 1.70055 / 27.58 | element 4, asphere |
| 8 | 61.472 | d8 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 15.463 | 3.8 | 1.6228 / 56.88 | element 5, asphere |
| 11 | -40 | 1 | 1.80518 / 25.43 | element 6 |
| 12 | -88.138 | 5.3 | air |  |
| 13 | -50.377 | 5.2 | 1.84666 / 23.82 | element 7, asphere |
| 14 | -1878.322 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.1021E-05 | -4.1253E-08 | -1.5615E-09 | 0 | 0 |
| 2 | 0 | 4.0994E-08 | -1.0122E-08 | -9.5172E-12 | -7.7077E-78 | 9.5055E-15 |
| 3 | 0 | -1.8878E-06 | -1.3878E-08 | 8.3605E-12 | -7.7077E-78 | 9.5055E-15 |
| 4 | 0 | -6.535E-07 | 4.0395E-09 | 2.1922E-11 | -7.7077E-78 | 9.5055E-15 |
| 5 | 0 | 1.2076E-05 | -1.0788E-07 | 1.9551E-10 | -7.7077E-78 | 9.5055E-15 |
| 7 | 0 | -4.2889E-05 | 1.3451E-07 | 9.6534E-10 | -7.7077E-78 | 9.5055E-15 |
| 8 | 0 | -6.1065E-05 | 1.0665E-07 | -9.8517E-10 | -2.6664E-12 | 9.5055E-15 |
| 10 | 0 | -1.0323E-05 | 8.0193E-08 | -3.0957E-09 | 2.4281E-11 | 9.5055E-15 |
| 13 | 0 | 4.1021E-05 | -4.1253E-08 | -1.5615E-09 | 0 | 0 |
| 14 | 0 | 9.9108E-05 | 2.3415E-07 | 2.5357E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
