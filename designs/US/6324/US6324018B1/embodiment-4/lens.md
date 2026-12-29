# Zoom lens, 15 elements, 28.958 to 173.982 mm, f/4.46 to 7.19

- lens: US6324018B1/embodiment-4
- source: US6324018B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.958 to 173.982
- f_number: 4.46 to 7.19
- half_field_deg: 38.3 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 28.958 to 173.982 mm at f/4.46 to 7.19, with a half
field of 38.3 to 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.958 | 4.459 | 38.3 | 0.869 | 18.24 | 8.338 | 37.181203 |
| 2 | 80.051 | 6.599 | 14.75 | 19.191 | 7.042 | 2.416 | 72.18609 |
| 3 | 173.982 | 7.187 | 6.85 | 38.753 | 1.2 | 0.7 | 80.691687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.155 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.825 | 8.7 | 1.48749 / 70.23 | element 2 |
| 3 | -342.981 | 0.2 | air |  |
| 4 | 47.599 | 4.85 | 1.48749 / 70.23 | element 3 |
| 5 | 184.187 | d5 | air |  |
| 6 | 80.819 | 1.65 | 1.7725 / 49.6 | element 4 |
| 7 | 15.682 | 5.05 | air |  |
| 8 | -56.407 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 27.582 | 0.2 | air |  |
| 10 | 23.611 | 3.75 | 1.84666 / 23.78 | element 6 |
| 11 | -91.859 | 1.25 | air |  |
| 12 | -24.112 | 1.3 | 1.741 / 52.64 | element 7 |
| 13 | -167.738 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 34.059 | 2.8 | 1.497 / 81.54 | element 8 |
| 16 | -39.784 | 0.2 | air |  |
| 17 | 51.563 | 2.1 | 1.48749 / 70.23 | element 9 |
| 18 | -96.456 | 2.557 | air |  |
| 19 | -29.599 | 1.25 | 1.80518 / 25.42 | element 10 |
| 20 | -81.881 | d20 | air |  |
| 21 | 34.353 | 3.5 | 1.56384 / 60.67 | element 11 |
| 22 | 283.363 | 7.777 | air |  |
| 23 | -64.167 | 1.65 | 1.72916 / 54.68 | element 12 |
| 24 | 41.187 | 0.677 | air |  |
| 25 | 86.31 | 3.7 | 1.51633 / 64.14 | element 13 |
| 26 | -25.043 | 0.15 | air |  |
| 27 | 46.002 | 4.2 | 1.51742 / 52.43 | element 14 |
| 28 | -69.503 | 2.999 | air |  |
| 29 | -20.959 | 1.5 | 1.8044 / 39.59 | element 15 |
| 30 | -40.119 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.958 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.176 | mm | 0.149 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 80.051 | mm | 0.32 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.176 | mm | 0.149 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 173.982 | mm | 0.696 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.176 | mm | 0.149 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 72.1861),
  `bf_3` (calculated 80.6917). The patent means something else, or the number was misread.
