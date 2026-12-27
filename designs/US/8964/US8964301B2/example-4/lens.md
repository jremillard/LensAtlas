# Zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.57

- lens: US8964301B2/example-4
- source: US8964301B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2 to 2.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.29
mm at f/2 to 2.57. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d11 | d15 | d17 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | 0.839 | 3.059 | 0.375 | 0.059 | -0.047113 |
| 2 | 1.19 | 2.39 | not given | 0.392 | 2.449 | 1.222 | 0.268 | -0.066576 |
| 3 | 1.29 | 2.57 | not given | 0.231 | 2.116 | 1.622 | 0.363 | -0.078852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.065 | 0.613 | 1.7725 / 49.6 | element 1 |
| 2 | 10.528 | 0.011 | air |  |
| 3 | 3.098 | 0.119 | 1.788 / 47.37 | element 2 |
| 4 | 1.568 | 0.589 | air |  |
| 5 | 5.811 | 0.113 | 1.788 / 47.37 | element 3 |
| 6 | 1.998 | 0.499 | air |  |
| 7 | -4.878 | 0.092 | 1.8467 / 23.78 | element 4 |
| 8 | 4.105 | 0.818 | air |  |
| 9 | -2.457 | 0.103 | 1.7292 / 54.68 | element 5 |
| 10 | -16.178 | 0.532 | 1.5174 / 52.43 | element 6 |
| 11 | -2.172 | d11 | air |  |
| 12 | 295.047 | 0.435 | 1.834 / 37.16 | element 7 |
| 13 | -5.88 | 0.011 | air |  |
| 14 | 4.539 | 0.255 | 1.804 / 46.57 | element 8 |
| 15 | 27.375 | d15 | air |  |
| 16 | 6.83 | 0.224 | 1.497 / 81.54 | element 9 |
| 17 | -6.762 | d17 | air |  |
| 18 | 2.414 | 0.213 | 1.5955 / 39.24 | element 10 |
| 19 | 1.541 | 0.147 | air |  |
| 20 | 11.336 | 0.191 | 1.5163 / 64.14 | element 11 |
| 21 | -3.395 | 0.119 | air |  |
| 22 | -1.373 | 0.073 | 1.801 / 34.97 | element 12 |
| 23 | 2.875 | 0.418 | 1.497 / 81.54 | element 13 |
| 24 | -2.143 | 0.073 | air |  |
| 25 | 6.904 | 0.524 | 1.497 / 81.54 | element 14 |
| 26 | -1.887 | d26 | air |  |
| 27 | 5.08 | 0.378 | 1.5163 / 64.14 | element 15 |
| 28 | -4.763 | 0.931 | air |  |
| 29 | infinity | 1.623 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 1.93444), `bf_3` (calculated 1.92216). The patent means something else, or the number
  was misread.
