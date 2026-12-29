# Zoom lens, 15 elements, 28.955 to 174.018 mm, f/4.34 to 7.24

- lens: US6324018B1/embodiment-3
- source: US6324018B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.955 to 174.018
- f_number: 4.34 to 7.24
- half_field_deg: 38.25 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 28.955 to 174.018 mm at f/4.34 to 7.24, with a half
field of 38.25 to 6.85 degrees. The table gives 3 positions.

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
| 1 | 28.955 | 4.341 | 38.25 | 0.901 | 18.241 | 7.632 | 37.183368 |
| 2 | 79.908 | 6.071 | 14.6 | 22.387 | 7.694 | 2.329 | 64.866587 |
| 3 | 174.018 | 7.236 | 6.85 | 37.385 | 1.3 | 0.9 | 82.187319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.057 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 58.098 | 8.5 | 1.48749 / 70.23 | element 2 |
| 3 | -294.72 | 0.1 | air |  |
| 4 | 46.553 | 5.15 | 1.48749 / 70.23 | element 3 |
| 5 | 167.69 | d5 | air |  |
| 6 | 89.219 | 1.65 | 1.7725 / 49.6 | element 4 |
| 7 | 15.159 | 5.05 | air |  |
| 8 | -47.99 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 32.861 | 0.1 | air |  |
| 10 | 25.281 | 3.7 | 1.84666 / 23.78 | element 6 |
| 11 | -71.756 | 1.25 | air |  |
| 12 | -24.087 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -135.22 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 33.434 | 2.8 | 1.497 / 81.54 | element 8 |
| 16 | -43.022 | 0.12 | air |  |
| 17 | 55.838 | 2.1 | 1.48749 / 70.23 | element 9 |
| 18 | -116.552 | 3.21 | air |  |
| 19 | -26.542 | 1.25 | 1.84666 / 23.78 | element 10 |
| 20 | -50.224 | d20 | air |  |
| 21 | 37.002 | 3.7 | 1.48749 / 70.23 | element 11 |
| 22 | 322.727 | 7.151 | air |  |
| 23 | 613.899 | 1.65 | 1.741 / 52.64 | element 12 |
| 24 | 39.776 | 0.891 | air |  |
| 25 | 97.09 | 3.8 | 1.51633 / 64.14 | element 13 |
| 26 | -30.282 | 0.15 | air |  |
| 27 | 43.894 | 4.3 | 1.53172 / 48.84 | element 14 |
| 28 | -42.235 | 1.961 | air |  |
| 29 | -22.71 | 1.5 | 1.79952 / 42.22 | element 15 |
| 30 | -151.448 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.955 | mm | 0.116 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.182 | mm | 0.149 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 79.908 | mm | 0.32 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.182 | mm | 0.149 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 174.018 | mm | 0.696 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.182 | mm | 0.149 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 64.8666),
  `bf_3` (calculated 82.1873). The patent means something else, or the number was misread.
