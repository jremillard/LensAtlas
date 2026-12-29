# Zoom lens, 8 elements, 39 to 138 mm, f/5.8 to 12.5

- lens: US6829100B2/embodiment-3
- source: US6829100B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 39 to 138
- f_number: 5.8 to 12.5
- half_field_deg: 28.5 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 138 mm at f/5.8 to 12.5, with a half field of 28.5 to
8.8 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.66 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.5 | 2.26 | 3.3 | 14.95 | 9.298934 |
| 2 | 70 | 8 | 16.9 | 9.72 | 3.3 | 7.49 | 28.17241 |
| 3 | 90 | 9.5 | 13.3 | 12.17 | 2.2 | 6.14 | 37.19164 |
| 4 | 110 | 10.4 | 10.8 | 14.01 | 0.3 | 6.2 | 42.64135 |
| 5 | 138 | 12.5 | 8.8 | 15.99 | 0.3 | 4.22 | 57.06693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.073 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -30.778 | 0.1 | air |  |
| 3 | 35.359 | 3.1 | 1.48749 / 70.2 | element 2 |
| 4 | -37.978 | d4 | air |  |
| 5 | -28.159 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 11.038 | 2.8 | 1.80518 / 25.4 | element 4 |
| 7 | 56.333 | d7 | air |  |
| 8 | 13.375 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 9.165 | 4.2 | 1.58636 / 60.9 | element 6 |
| 10 | -23.493 | d10 | air | asphere |
| 11 | 60.02 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -105.639 | 4.92 | air | asphere |
| 13 | -9.841 | 1.31 | 1.72916 / 54.7 | element 8 |
| 14 | -149.853 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.0528E-05 | -1.9227E-07 | 0 |
| 11 | 0 | 7.8954E-05 | -1.342E-06 | 1.2806E-08 |
| 12 | 0 | -4.969E-06 | -1.0601E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 110 | mm | 0.44 | printed | lens table of Embodiment 3 in text.md |
| f_5 | focal length | position 5 | 138 | mm | 0.552 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.29 | mm | 0.0372 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.16 | mm | 0.113 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.17 | mm | 0.149 | printed | lens table of Embodiment 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 42.62 | mm | 0.17 | printed | lens table of Embodiment 3 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 56.99 | mm | 0.228 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Zoom positions: the patent describes two ways to move the lens groups between the same two ends.
  The position at 90 mm belongs to the first one (Table 5), those at 70 and 110 mm to the second one
  (Table 6).
