# Zoom lens, 15 elements, 28.988 to 174.05 mm, f/4.51 to 7.23

- lens: US6324018B1/embodiment-1
- source: US6324018B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.988 to 174.05
- f_number: 4.51 to 7.23
- half_field_deg: 38.1 to 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 28.988 to 174.05 mm at f/4.51 to 7.23, with a half
field of 38.1 to 6.85 degrees. The table gives 3 positions.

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
| 1 | 28.988 | 4.512 | 38.1 | 0.849 | 18.757 | 6.928 | 37.173655 |
| 2 | 79.965 | 6.338 | 14.6 | 21.519 | 7.597 | 1.844 | 66.781522 |
| 3 | 174.05 | 7.232 | 6.85 | 37.861 | 0.993 | 0.727 | 80.290189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.043 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 57.525 | 8.7 | 1.48749 / 70.23 | element 2 |
| 3 | -278.427 | 0.2 | air |  |
| 4 | 47.1 | 4.85 | 1.48749 / 70.23 | element 3 |
| 5 | 165.603 | d5 | air |  |
| 6 | 82.786 | 1.65 | 1.7725 / 49.6 | element 4 |
| 7 | 15.333 | 5.1 | air |  |
| 8 | -46.341 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 30.62 | 0.2 | air |  |
| 10 | 25.147 | 3.75 | 1.84666 / 23.78 | element 6 |
| 11 | -70.534 | 1.25 | air |  |
| 12 | -24.075 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | -113.233 | d13 | air |  |
| 14 | infinity | 0.65 | air | stop |
| 15 | 30.726 | 2.8 | 1.497 / 81.54 | element 8 |
| 16 | -46.24 | 0.2 | air |  |
| 17 | 64.384 | 2.1 | 1.48749 / 70.23 | element 9 |
| 18 | -91.938 | 2.571 | air |  |
| 19 | -27.279 | 1.25 | 1.84666 / 23.78 | element 10 |
| 20 | -53.038 | d20 | air |  |
| 21 | 37.923 | 3.5 | 1.48749 / 70.23 | element 11 |
| 22 | 370.001 | 8.316 | air |  |
| 23 | 545.893 | 1.65 | 1.734 / 51.47 | element 12 |
| 24 | 43.816 | 1.349 | air |  |
| 25 | 123.168 | 3.8 | 1.51633 / 64.14 | element 13 |
| 26 | -42.648 | 0.15 | air |  |
| 27 | 60.117 | 4.3 | 1.53172 / 48.84 | element 14 |
| 28 | -39.155 | 2.28 | air |  |
| 29 | -20.524 | 1.5 | 1.8044 / 39.59 | element 15 |
| 30 | -49.11 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.988 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.172 | mm | 0.149 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 79.965 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.172 | mm | 0.149 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 174.05 | mm | 0.696 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.172 | mm | 0.149 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 66.7815),
  `bf_3` (calculated 80.2902). The patent means something else, or the number was misread.
