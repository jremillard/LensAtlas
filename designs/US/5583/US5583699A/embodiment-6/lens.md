# Zoom lens, 12 elements, 1 to 11.4 mm, f/1.66 to 1.76

- lens: US5583699A/embodiment-6
- source: US5583699A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.4
- f_number: 1.66 to 1.76
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 1 to 11.4 mm at f/1.66 to 1.76, with a
half field of 33.15 to 3.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 33.15 | 0.17 | 5.8 | 1.99 | 1.02 | 0.8944002 |
| 2 | 3.14 | not given | not given | 3.48 | 2.49 | 1.36 | 1.66 | 0.8893496 |
| 3 | 11.4 | 1.76 | 3.3 | 5.68 | 0.29 | 1.73 | 1.28 | 0.8926148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.8459 | 0.3061 | 1.84666 / 23.8 | element 1 |
| 2 | 6.867 | 1.1213 | 1.51633 / 64.2 | element 2 |
| 3 | 25.7908 | 0.0408 | air |  |
| 4 | 14.1586 | 0.5805 | 1.72 / 50.3 | element 3 |
| 5 | 59.9705 | 0.0408 | air |  |
| 6 | 6.1766 | 0.8523 | 1.72 / 50.3 | element 4 |
| 7 | 20.3556 | d7 | air |  |
| 8 | 10.6354 | 0.1633 | 1.7725 / 49.6 | element 5 |
| 9 | 1.4762 | 0.8341 | air |  |
| 10 | -4.4874 | 0.1429 | 1.6968 / 55.5 | element 6 |
| 11 | 3.6681 | 0.1712 | air |  |
| 12 | 3.1466 | 0.4133 | 1.84666 / 23.8 | element 7 |
| 13 | 17.8814 | d13 | air |  |
| 14 | infinity | 0.2449 | air | stop |
| 15 | 5.6434 | 0.4931 | 1.72 / 50.3 | element 8 |
| 16 | -5.6434 | 0.1199 | air |  |
| 17 | -3.0359 | 0.2041 | 1.68893 / 31.1 | element 9 |
| 18 | -4.576 | d18 | air |  |
| 19 | 3.8997 | 0.1633 | 1.84666 / 23.8 | element 10 |
| 20 | 1.9223 | 0.5267 | 1.51633 / 64.2 | element 11 |
| 21 | -17.5418 | 0.0306 | air |  |
| 22 | 4.2561 | 0.4404 | 1.48749 / 70.2 | element 12 |
| 23 | -7.8729 | d23 | air |  |
| 24 | infinity | 1.0204 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 3.14 | mm | 0.0126 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
