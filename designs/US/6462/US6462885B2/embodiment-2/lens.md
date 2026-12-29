# Zoom lens, 16 elements, 29 to 101.3 mm, f/4.39 to 5.75

- lens: US6462885B2/embodiment-2
- source: US6462885B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.3
- f_number: 4.39 to 5.75
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 16 elements with spherical surfaces only. The focal length is 29 to 101.3 mm at
f/4.39 to 5.75, with a half field of 36.75 to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.39 | 36.75 | 2 | 13.51 | 11.52 | 42.562739 |
| 2 | 55 | not given | not given | 10.87 | 6.31 | 8.3 | 59.493721 |
| 3 | 101.3 | 5.75 | 12.05 | 22.39 | 1.45 | 7.12 | 64.885505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.702 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 41.079 | 8.4 | 1.603112 / 60.6 | element 2 |
| 3 | 359.634 | 0.15 | air |  |
| 4 | 38.654 | 6.4 | 1.719995 / 50.2 | element 3 |
| 5 | 150.065 | d5 | air |  |
| 6 | 64.696 | 1.2 | 1.834807 / 42.7 | element 4 |
| 7 | 12.027 | 5 | air |  |
| 8 | -37.123 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 28.835 | 0.2 | air |  |
| 10 | 21.702 | 3.1 | 1.84666 / 23.9 | element 6 |
| 11 | -39.022 | 0.6 | air |  |
| 12 | -22.58 | 1 | 1.804 / 46.6 | element 7 |
| 13 | -120.841 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 37.553 | 0.9 | 1.805181 / 25.4 | element 8 |
| 16 | 25.97 | 3 | 1.6393 / 44.9 | element 9 |
| 17 | -45.144 | 0.2 | air |  |
| 18 | 41.663 | 3.3 | 1.570989 / 50.8 | element 10 |
| 19 | -14.86 | 0.9 | 1.84666 / 23.9 | element 11 |
| 20 | -38.349 | 1.5 | air |  |
| 21 | -42.901 | 2.2 | 1.84666 / 23.9 | element 12 |
| 22 | -13.652 | 0.9 | 1.749497 / 35.3 | element 13 |
| 23 | 91.409 | d23 | air |  |
| 24 | -133.59 | 3.8 | 1.48749 / 70.2 | element 14 |
| 25 | -21.523 | 0.2 | air |  |
| 26 | 107.117 | 3.8 | 1.48749 / 70.2 | element 15 |
| 27 | -42.147 | 2.6 | air |  |
| 28 | -19.781 | 1.4 | 1.84666 / 23.9 | element 16 |
| 29 | -33.679 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
