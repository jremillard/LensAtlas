# Zoom lens, 11 elements, 39.4 to 101 mm, f/4.63 to 6.3

- lens: US5002373A/embodiment-3
- source: US5002373A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101
- f_number: 4.63 to 6.3
- half_field_deg: 28.8 to 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system of inner focus type". It
has 11 elements with spherical surfaces only. The focal length is 39.4 to 101 mm at f/4.63 to 6.3,
with a half field of 28.8 to 19.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.4 | 4.63 | 28.8 | 3.466 | 18.023 | 10.042656 |
| 2 | 63.4 | not given | not given | 11.616 | 9.229 | 28.469757 |
| 3 | 101 | 6.3 | 19.7 | 16.508 | 2.637 | 57.616832 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.7088 | 1.5 | 1.834 / 37.16 | element 1 |
| 2 | 32.7103 | 1.1 | air |  |
| 3 | 43.0934 | 3.48 | 1.617 / 62.79 | element 2 |
| 4 | 418.8029 | 0.2 | air |  |
| 5 | 27.6719 | 5.2 | 1.51633 / 64.15 | element 3 |
| 6 | -102.5407 | d6 | air |  |
| 7 | -33.4624 | 1.3 | 1.7725 / 49.66 | element 4 |
| 8 | 21.4785 | 0.8 | air |  |
| 9 | 25.8782 | 2.51 | 1.80518 / 25.43 | element 5 |
| 10 | 12638.3302 | 8.2359 | air |  |
| 11 | infinity | 3.5 | air | stop |
| 12 | -155.2002 | 2.8 | 1.62004 / 36.25 | element 6 |
| 13 | -30.4655 | 0.1 | air |  |
| 14 | 26.1095 | 4 | 1.58904 / 53.2 | element 7 |
| 15 | -27.6198 | 1.15 | air |  |
| 16 | -20.2113 | 1.62 | 1.74 / 28.29 | element 8 |
| 17 | 29.0662 | 2.37 | air |  |
| 18 | 50.8321 | 3.285 | 1.56873 / 63.16 | element 9 |
| 19 | -20.3481 | d19 | air |  |
| 20 | -32.1896 | 3.297 | 1.78472 / 25.68 | element 10 |
| 21 | -17.963 | 1.5068 | air |  |
| 22 | -17.0004 | 1.6 | 1.7725 / 49.66 | element 11 |
| 23 | 125.422 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63.4 | mm | 0.254 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
