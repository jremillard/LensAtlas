# Zoom lens, 16 elements, 28.976 to 290.487 mm, f/4.82 to 7.65

- lens: US6324018B1/embodiment-9
- source: US6324018B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.976 to 290.487
- f_number: 4.82 to 7.65
- half_field_deg: 38.3 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 28.976 to 290.487 mm at f/4.82 to 7.65, with a half field
of 38.3 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.976 | 4.819 | 38.3 | 0.901 | 22.641 | 20.363 | 37.717287 |
| 2 | 90.643 | 6.461 | 13.05 | 22.162 | 9.62 | 7.568 | 77.372217 |
| 3 | 290.487 | 7.653 | 4.2 | 39.201 | 1.3 | 0.9 | 134.87257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.58 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 62.629 | 8.3 | 1.48749 / 70.23 | element 2 |
| 3 | -267.255 | 0.1 | air |  |
| 4 | 46.82 | 6 | 1.48749 / 70.23 | element 3 |
| 5 | 168.753 | d5 | air |  |
| 6 | 230.923 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 17.931 | 5.1 | air |  |
| 8 | -49.633 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 45.863 | 0.1 | air |  |
| 10 | 32.904 | 4.65 | 1.80518 / 25.42 | element 6 |
| 11 | -23.973 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -83.06 | 1.084 | air |  |
| 13 | -33.713 | 1.2 | 1.804 / 46.57 | element 8 |
| 14 | -515.583 | d14 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 54.213 | 4 | 1.497 / 81.54 | element 9 |
| 17 | -45.737 | 0.12 | air |  |
| 18 | 43.365 | 3.8 | 1.48749 / 70.23 | element 10 |
| 19 | -123.017 | 1.774 | air |  |
| 20 | -42.636 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -211.183 | d21 | air |  |
| 22 | 41.353 | 4.7 | 1.497 / 81.54 | element 12 |
| 23 | -161.067 | 5.159 | air |  |
| 24 | 323.865 | 1.65 | 1.7725 / 49.6 | element 13 |
| 25 | 67.167 | 1 | air |  |
| 26 | 79.385 | 3.7 | 1.51823 / 58.9 | element 14 |
| 27 | -231.468 | 0.15 | air |  |
| 28 | 43.639 | 4.4 | 1.54814 / 45.79 | element 15 |
| 29 | -112.898 | 5.036 | air |  |
| 30 | -81.165 | 1.5 | 1.83481 / 42.72 | element 16, asphere |
| 31 | 70.311 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 30 | 0 | -1.2826E-05 | -4.6618E-09 | -3.3351E-11 | 1.1244E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.976 | mm | 0.116 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.718 | mm | 0.151 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 90.643 | mm | 0.363 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.718 | mm | 0.151 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 290.487 | mm | 1.16 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.718 | mm | 0.151 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 77.3722),
  `bf_3` (calculated 134.873). The patent means something else, or the number was misread.
