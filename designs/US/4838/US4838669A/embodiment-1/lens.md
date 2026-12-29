# Zoom lens, 7 elements, 39.316 to 82.383 mm, f/4.65 to 6.21

- lens: US4838669A/embodiment-1
- source: US4838669A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.316 to 82.383
- f_number: 4.65 to 6.21
- half_field_deg: 28.79 to 19.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 39.316 to 82.383 mm at f/4.65 to 6.21,
with a half field of 28.79 to 19.66 degrees. The table gives 3 positions.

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
| 1 | 39.316 | 4.648 | 28.785 | 13.8086 | 6.993189 |
| 2 | 57.968 | not given | not given | 6.4481 | 25.428376 |
| 3 | 82.383 | 6.205 | 19.658 | 1.85 | 49.559803 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.7115 | 2.1421 | 1.744 / 44.73 | element 1 |
| 2 | 50.0884 | 1.7709 | air |  |
| 3 | -26.0969 | 2.5334 | 1.8044 / 39.58 | element 2 |
| 4 | 19.4547 | 0.7502 | air |  |
| 5 | 23.8846 | 8.099 | 1.58913 / 60.97 | element 3 |
| 6 | -25.5622 | 0.1696 | air |  |
| 7 | 62.0996 | 3.0273 | 1.56873 / 63.16 | element 4 |
| 8 | -31.3146 | 0.9702 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 891.7207 | 2.792 | 1.53172 / 48.9 | element 5 |
| 11 | -21.996 | 0.1947 | air |  |
| 12 | -36.4061 | 1.3714 | 1.72916 / 54.68 | element 6 |
| 13 | 101.9587 | 6.9837 | air |  |
| 14 | -14.0846 | 2 | 1.72916 / 54.68 | element 7 |
| 15 | -37.4899 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.316 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.993 | mm | 0.028 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 57.968 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.428 | mm | 0.102 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.383 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.56 | mm | 0.198 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
