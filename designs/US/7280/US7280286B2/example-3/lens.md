# Zoom lens, 18 elements, 18.5 to 131 mm, f/3.5

- lens: US7280286B2/example-3
- source: US7280286B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements with
spherical surfaces only. The focal length is 18.5 to 131 mm at f/3.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d23 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.5 | not given | 2.6 | 22.3 | 2.19 | 11.27 | 38.006358 |
| 2 | 50 | 3.5 | not given | 24.07 | 10 | 8.89 | 4.58 | 54.537649 |
| 3 | 131 | 3.5 | not given | 45.72 | 2.95 | 12.06 | 1.4 | 67.102102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.9082 | 1.8 | 1.801 / 35 | element 1 |
| 2 | 49.687 | 9 | 1.48749 / 70.4 | element 2 |
| 3 | -224.791 | 0.1 | air |  |
| 4 | 46.956 | 6 | 1.62041 / 60.3 | element 3 |
| 5 | 316.9778 | d5 | air |  |
| 6 | 216.4231 | 0.05 | 1.55389 / 38.1 | element 4 |
| 7 | 206.1173 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 12.4404 | 5.34 | air |  |
| 9 | -37.9219 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 35.3821 | 0.1 | air |  |
| 11 | 23.8316 | 4.6 | 1.7552 / 27.5 | element 7 |
| 12 | -28.0304 | 0.1 | air |  |
| 13 | -27.3391 | 0.8 | 1.7725 / 49.6 | element 8 |
| 14 | -617.9568 | d14 | air |  |
| 15 | 27.3384 | 2.8 | 1.48749 / 70.4 | element 9 |
| 16 | -23.5648 | 0.1 | air |  |
| 17 | 27.017 | 3.2 | 1.497 / 81.6 | element 10 |
| 18 | -18.0824 | 0.8 | 1.8044 / 39.6 | element 11 |
| 19 | 271.523 | d19 | air |  |
| 20 | -31.5712 | 0.8 | 1.7725 / 49.6 | element 12 |
| 21 | 28.147 | 0.05 | air |  |
| 22 | 27.0514 | 2.6 | 1.7552 / 27.5 | element 13 |
| 23 | 330.4626 | d23 | air |  |
| 24 | 73.4933 | 0.05 | 1.55389 / 38.1 | element 14 |
| 25 | 72.6785 | 1.1 | 1.7725 / 49.6 | element 15 |
| 26 | 24.2461 | 0.1 | air |  |
| 27 | 24.6955 | 7 | 1.6968 / 55.5 | element 16 |
| 28 | -24.4542 | 0.1 | air |  |
| 29 | -388.8859 | 4 | 1.5168 / 64.1 | element 17 |
| 30 | -28.741 | 1.45 | air |  |
| 31 | -17.9015 | 1.1 | 1.7552 / 27.5 | element 18 |
| 32 | -47.2127 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
