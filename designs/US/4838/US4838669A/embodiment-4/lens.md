# Zoom lens, 7 elements, 36.224 to 67.628 mm, f/4.6 to 5.8

- lens: US4838669A/embodiment-4
- source: US4838669A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.224 to 67.628
- f_number: 4.6 to 5.8
- half_field_deg: 30.8 to 18.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36.224 to 67.628 mm at f/4.6 to 5.8, with
a half field of 30.8 to 18.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.224 | 4.6 | 30.805 | 13.2058 | 6.999608 |
| 2 | 49.998 | not given | not given | 6.7786 | 21.750655 |
| 3 | 67.628 | 5.8 | 18.112 | 2.372 | 40.631862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.5972 | 2.5416 | 1.744 / 44.73 | element 1 |
| 2 | 43.5788 | 1.5237 | air |  |
| 3 | -21.2277 | 1.6115 | 1.8044 / 39.58 | element 2 |
| 4 | 21.6777 | 0.808 | air |  |
| 5 | 26.8685 | 7.0289 | 1.56873 / 63.16 | element 3 |
| 6 | -18.6121 | 0.15 | air |  |
| 7 | 42.5743 | 2.6665 | 1.56873 / 63.16 | element 4 |
| 8 | -43.5531 | 1.4148 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -156.688 | 2.5954 | 1.53172 / 48.9 | element 5 |
| 11 | -20.5544 | 0.19 | air |  |
| 12 | -47.2134 | 1.2 | 1.741 / 52.68 | element 6 |
| 13 | 102.9265 | 5.3343 | air |  |
| 14 | -12.6006 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -31.0876 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.224 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 49.998 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.751 | mm | 0.087 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 67.628 | mm | 0.271 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.632 | mm | 0.163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
