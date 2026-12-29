# Zoom lens, 7 elements, 36.228 to 67.638 mm, f/4.6 to 5.8

- lens: US4838669A/embodiment-2
- source: US4838669A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.228 to 67.638
- f_number: 4.6 to 5.8
- half_field_deg: 30.8 to 18.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 36.228 to 67.638 mm at f/4.6 to 5.8, with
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
| 1 | 36.228 | 4.6 | 30.805 | 11.9702 | 7.001537 |
| 2 | 50.004 | not given | not given | 5.8803 | 21.384746 |
| 3 | 67.638 | 5.8 | 18.114 | 1.7049 | 39.796083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7413 | 2.849 | 1.744 / 44.73 | element 1 |
| 2 | 39.2345 | 1.6748 | air |  |
| 3 | -18.912 | 2.4418 | 1.8044 / 39.58 | element 2 |
| 4 | 20.0589 | 0.3366 | air |  |
| 5 | 22.2996 | 6.1831 | 1.58913 / 60.97 | element 3 |
| 6 | -17.6773 | 0.2281 | air |  |
| 7 | 39.7554 | 2.5483 | 1.56384 / 60.69 | element 4 |
| 8 | -38.8891 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 308.7292 | 2.8664 | 1.53256 / 45.91 | element 5 |
| 11 | -20.4908 | 0.1516 | air |  |
| 12 | -33.6327 | 1.2 | 1.741 / 52.68 | element 6 |
| 13 | 86.216 | 6.3305 | air |  |
| 14 | -12.9571 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -31.3922 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.228 | mm | 0.145 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.001 | mm | 0.028 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50.004 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.385 | mm | 0.0855 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.638 | mm | 0.271 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.796 | mm | 0.159 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
