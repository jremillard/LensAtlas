# Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-12
- source: US4838669A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 5.6
- half_field_deg: 31.7 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 35 to 70 mm at f/4.5 to 5.6, with a half
field of 31.7 to 17.5 degrees. The table gives 3 positions.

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
| 1 | 35 | 4.5 | 31.7 | 12.26 | 7.00023 |
| 2 | 50 | not given | not given | 6.129 | 22.121667 |
| 3 | 70 | 5.6 | 17.5 | 2.042 | 42.280982 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.37 | 2.62 | 1.744 / 44.73 | element 1 |
| 2 | 39.177 | 1.46 | air |  |
| 3 | -19.525 | 1.57 | 1.8044 / 39.58 | element 2 |
| 4 | 20.977 | 0.84 | air |  |
| 5 | 26.81 | 6.85 | 1.56873 / 63.16 | element 3 |
| 6 | -18.461 | 0.15 | air |  |
| 7 | 38.341 | 2.75 | 1.56873 / 63.16 | element 4 |
| 8 | -34.565 | 1.48 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 401.98 | 2.88 | 1.53172 / 48.9 | element 5 |
| 11 | -20.853 | 0.19 | air |  |
| 12 | -43.155 | 1.2 | 1.741 / 52.68 | element 6 |
| 13 | 67.947 | 5.39 | air |  |
| 14 | -12.006 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -32.003 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
