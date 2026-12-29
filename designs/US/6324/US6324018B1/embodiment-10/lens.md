# Zoom lens, 16 elements, 28.978 to 290.521 mm, f/4.76 to 7.31

- lens: US6324018B1/embodiment-10
- source: US6324018B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.978 to 290.521
- f_number: 4.76 to 7.31
- half_field_deg: 36.55 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 28.978 to 290.521 mm at f/4.76 to 7.31, with a half field
of 36.55 to 4.2 degrees. The table gives 3 positions.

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
| 1 | 28.978 | 4.757 | 36.55 | 0.901 | 24.841 | 21.195 | 37.452573 |
| 2 | 90.761 | 6.281 | 12.95 | 20.696 | 10.507 | 7.819 | 76.02883 |
| 3 | 290.521 | 7.312 | 4.2 | 36.668 | 1.3 | 0.9 | 130.172309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.108 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 59.095 | 10.203 | 1.48749 / 70.23 | element 2 |
| 3 | -295.896 | 0.1 | air |  |
| 4 | 45.255 | 6 | 1.48749 / 70.23 | element 3 |
| 5 | 174.598 | d5 | air |  |
| 6 | 110.881 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 17.935 | 5.1 | air |  |
| 8 | -102.031 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 36.19 | 0.1 | air |  |
| 10 | 28.555 | 4.65 | 1.80518 / 25.42 | element 6 |
| 11 | -26.446 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -630.163 | 1.732 | air |  |
| 13 | -31.197 | 1.2 | 1.804 / 46.57 | element 8 |
| 14 | -270.431 | d14 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 53.477 | 4 | 1.497 / 81.54 | element 9 |
| 17 | -45.246 | 0.12 | air |  |
| 18 | 40.401 | 3.3 | 1.48749 / 70.23 | element 10 |
| 19 | -392.693 | 2.538 | air |  |
| 20 | -43.283 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -184.143 | d21 | air |  |
| 22 | 42.736 | 4.7 | 1.497 / 81.54 | element 12 |
| 23 | -148.858 | 4.519 | air |  |
| 24 | 260.713 | 1.65 | 1.7725 / 49.6 | element 13 |
| 25 | 63.915 | 1.2 | air |  |
| 26 | 73.603 | 3.7 | 1.51823 / 58.9 | element 14 |
| 27 | -250.429 | 0.15 | air |  |
| 28 | 37.201 | 4.4 | 1.54814 / 45.79 | element 15 |
| 29 | -189.167 | 4.247 | air |  |
| 30 | -169.429 | 1.5 | 1.83481 / 42.72 | element 16, asphere |
| 31 | 48.408 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 30 | 0 | -1.2971E-05 | -1.559E-09 | -3.7768E-11 | 1.5899E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.978 | mm | 0.116 | printed | lens table of Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.188 | mm | 0.149 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 90.761 | mm | 0.363 | printed | lens table of Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.188 | mm | 0.149 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 290.521 | mm | 1.16 | printed | lens table of Embodiment 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.188 | mm | 0.149 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 37.4526),
  `bf_2` (calculated 76.0288), `bf_3` (calculated 130.172). The patent means something else, or the
  number was misread.
