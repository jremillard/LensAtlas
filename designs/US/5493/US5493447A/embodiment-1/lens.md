# Zoom lens, 10 elements, 39 to 107 mm, f/4.2 to 8

- lens: US5493447A/embodiment-1
- source: US5493447A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4.2 to 8
- half_field_deg: 28.8 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4.2 to 8, with a half field of 28.8
to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.2 | 28.8 | 2.3824 | 4.116 | 13.7933 | 7.36424 |
| 2 | 70 | 6 | 16.7 | 11.7053 | 2.3894 | 6.197 | 25.626622 |
| 3 | 107 | 8 | 11.2 | 17.1107 | 1.3753 | 1.8057 | 46.35685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.7779 | 1.3 | 1.80518 / 25.35 | element 1 |
| 2 | 16.9083 | 0.5 | air |  |
| 3 | 16.6118 | 3 | 1.62041 / 60.14 | element 2 |
| 4 | 68.217 | d4 | air |  |
| 5 | -19.9423 | 1 | 1.77279 / 49.45 | element 3 |
| 6 | 17.3292 | 2.5 | 1.75692 / 31.62 | element 4 |
| 7 | -68.9474 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | -515.1143 | 2 | 1.62041 / 60.14 | element 5 |
| 10 | -26.8403 | 0.1 | air |  |
| 11 | 50.7926 | 3 | 1.5186 / 69.98 | element 6 |
| 12 | -12.1065 | 1 | 1.78472 / 25.8 | element 7 |
| 13 | -21.2426 | d13 | air |  |
| 14 | -36.6 | 2.6 | 1.78472 / 25.8 | element 8 |
| 15 | -17.6696 | 1.3 | air |  |
| 16 | -17.913 | 1.3 | 1.77279 / 49.45 | element 9 |
| 17 | -198.7126 | 4 | air |  |
| 18 | -16.8705 | 1.2 | 1.67025 / 57.53 | element 10 |
| 19 | -52.3365 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.3623 | mm | 0.0294 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.6179 | mm | 0.102 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.3342 | mm | 0.185 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
