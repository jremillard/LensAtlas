# Zoom lens, 12 elements, 5.8 to 17.3 mm

- lens: US7031074B2/example-2-1
- source: US7031074B2
- example: Example 2-1, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 12 elements with spherical surfaces only. The focal length is 5.8 to 17.3 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.8 | not given | not given | 1.2 | 14.95 | 7.24 | 2 | 0.995536 |
| 2 | 11.6 | not given | not given | 11.32 | 4.83 | 3.95 | 5.3 | 0.987593 |
| 3 | 17.3 | not given | not given | 15.14 | 1.01 | 1 | 8.25 | 0.977547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 47.947 | 4 | 1.7725 / 49.62 | element 2 |
| 3 | 777.8 | 0.1 | air |  |
| 4 | 34 | 3.13 | 1.62299 / 58.12 | element 3 |
| 5 | 174.44 | d5 | air |  |
| 6 | -86.538 | 1 | 1.697 / 48.51 | element 4 |
| 7 | 7.654 | 5 | air |  |
| 8 | -12.1 | 3.5 | 1.51742 / 52.15 | element 5 |
| 9 | 19.645 | 3.22 | 1.7495 / 35.04 | element 6 |
| 10 | -23.799 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.864 | 3.1 | 1.744 / 44.72 | element 7 |
| 13 | -214.33 | 1.25 | air |  |
| 14 | 16.47 | 0.8 | 1.7552 / 27.53 | element 8 |
| 15 | 7.8 | 4.5 | 1.5168 / 64.2 | element 9 |
| 16 | -124 | 0.8 | 1.7552 / 27.53 | element 10 |
| 17 | 8.71 | 0.61 | air |  |
| 18 | 17.585 | 2.25 | 1.62041 / 60.34 | element 11 |
| 19 | -34.112 | d19 | air |  |
| 20 | 10.92 | 2.53 | 1.48749 / 70.44 | element 12 |
| 21 | 100 | 3.16 | air |  |
| 22 | infinity | 3.26 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
