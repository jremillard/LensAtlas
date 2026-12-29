# Zoom lens, 7 elements, 36.221 to 67.608 mm, f/4.6 to 5.8

- lens: US4838669A/embodiment-3
- source: US4838669A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.221 to 67.608
- f_number: 4.6 to 5.8
- half_field_deg: 30.81 to 18.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36.221 to 67.608 mm at f/4.6 to 5.8, with
a half field of 30.81 to 18.11 degrees. The table gives 3 positions.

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
| 1 | 36.221 | 4.599 | 30.81 | 13.9651 | 6.998635 |
| 2 | 49.989 | not given | not given | 7.2741 | 22.19703 |
| 3 | 67.608 | 5.798 | 18.1105 | 2.6866 | 41.647176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7139 | 1.9916 | 1.744 / 44.73 | element 1 |
| 2 | 54.51 | 1.3094 | air |  |
| 3 | -19.4194 | 1.0817 | 1.834 / 37.16 | element 2 |
| 4 | 39.8516 | 0.5607 | air |  |
| 5 | -475.5982 | 6.1795 | 1.56873 / 63.16 | element 3 |
| 6 | -17.2283 | 0.1484 | air |  |
| 7 | 41.5222 | 2.7802 | 1.56873 / 63.16 | element 4 |
| 8 | -32.2436 | 0.8149 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5630.4118 | 2.9239 | 1.53172 / 48.9 | element 5 |
| 11 | -20.9782 | 0.1 | air |  |
| 12 | -40.2758 | 1.2 | 1.741 / 52.68 | element 6 |
| 13 | 87.8432 | 5.8882 | air |  |
| 14 | -12.92 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -30.1082 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.221 | mm | 0.145 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.999 | mm | 0.028 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.989 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.197 | mm | 0.0888 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 67.608 | mm | 0.27 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.647 | mm | 0.167 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
