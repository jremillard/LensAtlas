# Zoom lens, 8 elements, 36.21 to 68.38 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-2
- source: US4726666A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.21 to 68.38
- f_number: 3.6 to 4.6
- half_field_deg: 31.5 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Two-group zoom lens". It has 8
elements and 2 aspheric surfaces. The focal length is 36.21 to 68.38 mm at f/3.6 to 4.6, with a half
field of 31.5 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.21 | 3.6 | 31.5 | 36.61 | 38.641458 |
| 2 | 51.17 | not given | not given | 16.96 | 47.300738 |
| 3 | 68.38 | 4.6 | 17.5 | 4.99 | 57.259764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.271 | 1.4 | 1.72342 / 38 | element 1 |
| 2 | 23.622 | 4.3 | air |  |
| 3 | 67.232 | 1.4 | 1.8061 / 40.9 | element 2 |
| 4 | 35.092 | 2.4 | air |  |
| 5 | 28.985 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 68.901 | d6 | air |  |
| 7 | 18.155 | 3.9 | 1.62299 / 58.2 | element 4 |
| 8 | 85.686 | 0.2 | air |  |
| 9 | 19.335 | 3.6 | 1.51633 / 64.1 | element 5 |
| 10 | 59.14 | 0.4 | air |  |
| 11 | 111.728 | 4.5 | 1.80518 / 25.4 | element 6 |
| 12 | 12.753 | 1.6 | air |  |
| 13 | 16.168 | 3.5 | 1.72825 / 28.5 | element 7 |
| 14 | 37.823 | 2.1 | air |  |
| 15 | -39.999 | 1.5 | 1.492 / 55 | element 8, asphere |
| 16 | -46.267 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 27.5664 | -2.97864E-05 | 5.19308E-07 | 1.00146E-08 | 5.50329E-12 | 3.81699E-12 |
| 16 | 6.08956 | -5.7632E-06 | 3.61046E-07 | -3.855E-09 | 3.49243E-10 | -4.24563E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.21 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.64 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 51.17 | mm | 0.205 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68.38 | mm | 0.274 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.31 | mm | 0.189 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.27 | mm | 0.229 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
