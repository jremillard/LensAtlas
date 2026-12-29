# Zoom lens, 14 elements, 76.6 to 291.94 mm, f/4.1 to 5.8

- lens: US6124972A/example-7
- source: US6124972A
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 76.6 to 291.94
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having an image stabilizing
function". It has 14 elements with spherical surfaces only. The focal length is 76.6 to 291.94 mm at
f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 76.6 | 4.1 | not given | 4 | 35.27 | 25.05 | 5.62 | 24.3 | 44.980218 |
| 2 | 119.14 | not given | not given | 31.5 | 27.29 | 33.04 | 8.76 | 21.17 | 44.969153 |
| 3 | 291.94 | 5.8 | not given | 59 | 2.12 | 58.2 | 25.13 | 4.79 | 45.082871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.68 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 66.24 | 6.8 | 1.51633 / 64.2 | element 2 |
| 3 | -729.65 | 0.2 | air |  |
| 4 | 207.49 | 4.6 | 1.48749 / 70.2 | element 3 |
| 5 | -314.15 | d5 | air |  |
| 6 | -98.99 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 71.8 | 4.5 | air |  |
| 8 | -33.15 | 1.5 | 1.51633 / 64.2 | element 5 |
| 9 | 81.89 | 3.5 | 1.84666 / 23.8 | element 6 |
| 10 | -162.12 | d10 | air |  |
| 11 | 72.84 | 4.3 | 1.60311 / 60.7 | element 7 |
| 12 | -67.18 | 0.2 | air |  |
| 13 | 56.13 | 4.5 | 1.48749 / 70.2 | element 8 |
| 14 | -56.03 | 1.5 | 1.834 / 37.2 | element 9 |
| 15 | 146.88 | 2.5 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -36.43 | 2.5 | 1.51633 / 64.2 | element 10 |
| 18 | -43.73 | d18 | air |  |
| 19 | 45.08 | 2 | 1.80518 / 25.4 | element 11 |
| 20 | 31.75 | 7 | 1.51112 / 60.5 | element 12 |
| 21 | -111.22 | d21 | air |  |
| 22 | -41.36 | 1.5 | 1.7725 / 49.6 | element 13 |
| 23 | 193.42 | 3.7 | 1.80518 / 25.4 | element 14 |
| 24 | -149.01 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.6 | mm | 0.306 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 119.14 | mm | 0.477 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 291.94 | mm | 1.17 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
