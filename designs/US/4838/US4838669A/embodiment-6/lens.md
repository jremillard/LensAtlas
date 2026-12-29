# Zoom lens, 8 elements, 36 to 67.9 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-6
- source: US4838669A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 4.5 to 5.6
- half_field_deg: 30.95 to 18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements with spherical surfaces only. The focal length is 36 to 67.9 mm at f/4.5 to 5.6, with a
half field of 30.95 to 18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 36 | 4.5 | 30.95 | 10.827 | 6.996227 |
| 2 | 50 | not given | not given | 5.474 | 20.359817 |
| 3 | 67.9 | 5.6 | 18 | 1.845 | 37.447132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.418 | 2.62 | 1.744 / 44.73 | element 1 |
| 2 | 47.413 | 1.6 | air |  |
| 3 | -20.759 | 1.57 | 1.8044 / 39.58 | element 2 |
| 4 | 19.264 | 0.84 | air |  |
| 5 | 27.319 | 6.29 | 1.56873 / 63.16 | element 3 |
| 6 | -20.402 | 0.15 | air |  |
| 7 | 43.589 | 2.75 | 1.56873 / 63.16 | element 4 |
| 8 | -23.748 | 0.5 | air |  |
| 9 | -50.103 | 1.63 | 1.713 / 53.84 | element 5 |
| 10 | -63.01 | 1.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 325.39 | 3.88 | 1.53172 / 48.9 | element 6 |
| 13 | -16.879 | 0.19 | air |  |
| 14 | -26.717 | 1.2 | 1.741 / 52.68 | element 7 |
| 15 | 87.199 | 4.68 | air |  |
| 16 | -11.175 | 1.75 | 1.72916 / 54.68 | element 8 |
| 17 | -26.861 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
