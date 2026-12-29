# Zoom lens, 8 elements, 39 to 140 mm, f/5.8 to 12.8

- lens: US6829100B2/embodiment-2
- source: US6829100B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 39 to 140
- f_number: 5.8 to 12.8
- half_field_deg: 28.5 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 140 mm at f/5.8 to 12.8, with a half field of 28.5 to
8.6 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.5 | 2.3 | 3.3 | 14.44 | 9.099404 |
| 2 | 70 | 9.5 | 16.9 | 9.5 | 3.3 | 6.96 | 27.96741 |
| 3 | 90 | 9.9 | 13.2 | 11.5 | 1.5 | 6.41 | 35.49195 |
| 4 | 110 | 10.4 | 10.9 | 15.5 | 0.5 | 5.07 | 42.01677 |
| 5 | 140 | 12.8 | 8.6 | 16.9 | 0.5 | 3.17 | 57.67611 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.49 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -30.306 | 0.1 | air |  |
| 3 | 36.119 | 3.1 | 1.48749 / 70.2 | element 2 |
| 4 | -36.119 | d4 | air |  |
| 5 | -31.225 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 11.466 | 2.68 | 1.80518 / 25.4 | element 4 |
| 7 | 74.351 | d7 | air |  |
| 8 | 13.341 | 1.93 | 1.84666 / 23.8 | element 5 |
| 9 | 9.336 | 4.2 | 1.58636 / 60.9 | element 6 |
| 10 | -25.111 | d10 | air | asphere |
| 11 | 43.284 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -462.439 | 5.11 | air | asphere |
| 13 | -9.944 | 1.38 | 1.72916 / 54.7 | element 8 |
| 14 | -182.688 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.9652E-05 | -1.2665E-07 | 0 |
| 11 | 0 | 5.9835E-05 | -9.289E-07 | 1.0123E-08 |
| 12 | 0 | -2.0328E-05 | -8.0651E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 110 | mm | 0.44 | printed | lens table of Embodiment 2 in text.md |
| f_5 | focal length | position 5 | 140 | mm | 0.56 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28 | mm | 0.112 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.47 | mm | 0.142 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 42.02 | mm | 0.168 | printed | lens table of Embodiment 2 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 57.76 | mm | 0.231 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Zoom positions: the patent describes two ways to move the lens groups between the same two ends.
  The position at 90 mm belongs to the first one (Table 3), those at 70 and 110 mm to the second one
  (Table 4).
