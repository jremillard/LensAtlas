# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4629294A/example-2
- source: US4629294A
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- half_field_deg: 12.2 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 100 to 300 mm at f/5.6, with a half field of 12.2 to 4.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.2 | 1.2867 | 37.0072 | 19.4382 | 85.695727 |
| 2 | 172 | 5.6 | not given | 28.9894 | 20.51 | 27.6651 | 85.06743 |
| 3 | 300 | 5.6 | 4.1 | 56.6921 | 4.0128 | 2.2583 | 118.067571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.795 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 58.259 | 6 | 1.48749 / 70.1 | element 2 |
| 3 | 119.806 | 0.2 | air |  |
| 4 | 76.784 | 5.5 | 1.48749 / 70.1 | element 3 |
| 5 | -950.411 | d5 | air |  |
| 6 | -87.416 | 2.4 | 1.84666 / 23.9 | element 4 |
| 7 | -48.398 | 1 | 1.6968 / 55.5 | element 5 |
| 8 | 93.925 | 2.93 | air |  |
| 9 | -74.52 | 2.1 | 1.80518 / 25.4 | element 6 |
| 10 | -37.764 | 1 | 1.7725 / 49.6 | element 7 |
| 11 | 1739.31 | d11 | air |  |
| 12 | 823.111 | 5.3 | 1.497 / 81.6 | element 8 |
| 13 | -29.04 | 2.4 | 1.84666 / 23.9 | element 9 |
| 14 | -40.282 | 0.1 | air |  |
| 15 | 87.761 | 3.3 | 1.48749 / 70.1 | element 10 |
| 16 | -141.455 | d16 | air |  |
| 17 | -39.52 | 2.5 | 1.61405 / 55 | element 11 |
| 18 | -193.451 | 15.21 | air |  |
| 19 | -407.647 | 4 | 1.7725 / 49.6 | element 12 |
| 20 | -49.67 | 25.6 | air |  |
| 21 | -31.864 | 2 | 1.7725 / 49.6 | element 13 |
| 22 | -36.503 | 0.1 | air |  |
| 23 | 227.519 | 4 | 1.63636 / 35.4 | element 14 |
| 24 | 73.558 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 172 | mm | 0.688 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
