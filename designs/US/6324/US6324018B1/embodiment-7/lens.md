# Zoom lens, 15 elements, 28.97 to 290.485 mm, f/4.85 to 7.3

- lens: US6324018B1/embodiment-7
- source: US6324018B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 290.485
- f_number: 4.85 to 7.3
- half_field_deg: 38.2 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements and
2 aspheric surfaces. The focal length is 28.97 to 290.485 mm at f/4.85 to 7.3, with a half field of
38.2 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.97 | 4.851 | 38.2 | 0.901 | 24.865 | 19.384 | 38.408852 |
| 2 | 90.603 | 6.376 | 13.15 | 21.302 | 10.746 | 8.043 | 76.469022 |
| 3 | 290.485 | 7.296 | 4.2 | 37.559 | 1.3 | 0.9 | 128.498109 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.595 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.69 | 7.682 | 1.48749 / 70.23 | element 2 |
| 3 | -580.651 | 0.1 | air |  |
| 4 | 43.579 | 6 | 1.48749 / 70.23 | element 3 |
| 5 | 160.596 | d5 | air |  |
| 6 | 424.713 | 1.65 | 1.816 / 46.62 | element 4 |
| 7 | 17.026 | 5.05 | air |  |
| 8 | -50.556 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 87.065 | 0.1 | air | asphere |
| 10 | 38.226 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -41.611 | 1.25 | air |  |
| 12 | -28.094 | 1.289 | 1.741 / 52.64 | element 7 |
| 13 | 127.887 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 41.599 | 4 | 1.497 / 81.54 | element 8 |
| 16 | -50.428 | 0.12 | air |  |
| 17 | 47.764 | 3.8 | 1.48749 / 70.23 | element 9 |
| 18 | -279.212 | 2.212 | air |  |
| 19 | -40.224 | 1.25 | 1.84666 / 23.78 | element 10 |
| 20 | -135.1 | d20 | air |  |
| 21 | 39.86 | 4.7 | 1.497 / 81.54 | element 11 |
| 22 | -201.712 | 3.277 | air |  |
| 23 | 195.178 | 1.65 | 1.7725 / 49.6 | element 12 |
| 24 | 58.552 | 1 | air |  |
| 25 | 59.822 | 3.7 | 1.51823 / 58.9 | element 13 |
| 26 | -664.625 | 0.15 | air |  |
| 27 | 39.594 | 4.4 | 1.54814 / 45.79 | element 14 |
| 28 | -184.22 | 4.288 | air |  |
| 29 | -119.534 | 1.5 | 1.83481 / 42.72 | element 15, asphere |
| 30 | 55.043 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -5.8932E-06 | -2.4765E-08 | 1.5369E-10 | -1.4483E-12 |
| 29 | 0 | -1.3795E-05 | -1.8049E-08 | 1.286E-10 | -4.9007E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.407 | mm | 0.154 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 90.603 | mm | 0.362 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.407 | mm | 0.154 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 290.485 | mm | 1.16 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.407 | mm | 0.154 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 76.469),
  `bf_3` (calculated 128.498). The patent means something else, or the number was misread.
