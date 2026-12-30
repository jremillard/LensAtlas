# Zoom lens, 20 elements, 35.9 mm, f/4 to 5.6

- lens: US4896950A/example-3
- source: US4896950A
- example: Example 3, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 20 elements with spherical surfaces only. The focal length is 35.9 mm at f/4 to 5.6, with a half
field of 31 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d27 | d30 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 4 | 31 | 2.82 | 59.82 | 3.87 | 4.72 | 57.53 | 39.266053 |
| 2 | not given | not given | not given | 35.56 | 26.99 | 4.4 | 45.02 | 44.14 | 39.276596 |
| 3 | not given | 5.6 | 3.6 | 62.34 | 4.63 | 3.91 | 77.99 | 29.61 | 39.2534 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.91 | 3.08 | 1.76182 / 26.6 | element 1 |
| 2 | 69.29 | 9 | 1.43387 / 95.1 | element 2 |
| 3 | -1081.81 | 0.14 | air |  |
| 4 | 70.6 | 5.78 | 1.497 / 81.6 | element 3 |
| 5 | 286.56 | d5 | air |  |
| 6 | 153.47 | 1.91 | 1.883 / 40.8 | element 4 |
| 7 | 24.17 | 8.43 | air |  |
| 8 | -74.17 | 1.14 | 1.883 / 40.8 | element 5 |
| 9 | 49.1 | 2.85 | 1.80518 / 25.4 | element 6 |
| 10 | 160 | 0.19 | air |  |
| 11 | 44.76 | 7.17 | 1.84666 / 23.9 | element 7 |
| 12 | -57.4 | 1.87 | air |  |
| 13 | -40.93 | 1.31 | 1.883 / 40.8 | element 8 |
| 14 | 202.06 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 103.68 | 4 | 1.50137 / 56.4 | element 9 |
| 17 | -138.79 | 0.11 | air |  |
| 18 | 71 | 4.21 | 1.49388 / 66.1 | element 10 |
| 19 | 542 | 0.11 | air |  |
| 20 | 48.25 | 5.26 | 1.48749 / 70.2 | element 11 |
| 21 | 191.39 | 1.03 | air |  |
| 22 | 151.79 | 4.13 | 1.84666 / 23.9 | element 12 |
| 23 | 38.62 | 3.1 | air |  |
| 24 | 243.36 | 4.13 | 1.51118 / 51 | element 13 |
| 25 | -118.07 | 0.1 | air |  |
| 26 | 66.89 | 4.13 | 1.51118 / 51 | element 14 |
| 27 | -702.77 | d27 | air |  |
| 28 | -131.13 | 3.08 | 1.883 / 40.8 | element 15 |
| 29 | 77 | 3.99 | 1.80518 / 25.4 | element 16 |
| 30 | 2511.27 | d30 | air |  |
| 31 | -322.1 | 6.5 | 1.50657 / 62 | element 17 |
| 32 | -37.2 | 0.1 | air |  |
| 33 | 198.29 | 6.5 | 1.48749 / 70.2 | element 18 |
| 34 | -74.31 | 2.75 | air |  |
| 35 | -35.53 | 2.29 | 1.8061 / 40.9 | element 19 |
| 36 | -167.6 | 0.1 | air |  |
| 37 | 29.79 | 4.03 | 1.51633 / 64.1 | element 20 |
| 38 | 31.51 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length only for position 1. The calculated ones of the other positions
  are in the last place of a zoom from 36 to about 342 mm; the paraxial focus stays within 0.03 mm
  at all three positions, as it should.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
