# Zoom lens, 16 elements, 1 to 1.29 mm, f/2 to 2.48

- lens: US8964301B2/example-6
- source: US8964301B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2 to 2.48
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.29
mm at f/2 to 2.48. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d16 | d20 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | 0.696 | 2.627 | 0.517 | 0.043 | -0.034616 |
| 2 | 1.19 | 2.33 | not given | 0.318 | 1.962 | 1.327 | 0.276 | -0.049465 |
| 3 | 1.29 | 2.48 | not given | 0.186 | 1.605 | 1.72 | 0.373 | -0.057944 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.798 | 0.572 | 1.7725 / 49.6 | element 1 |
| 2 | 9.712 | 0.01 | air |  |
| 3 | 2.963 | 0.112 | 1.7725 / 49.6 | element 2 |
| 4 | 1.58 | 0.491 | air |  |
| 5 | 4.051 | 0.107 | 1.788 / 47.37 | element 3 |
| 6 | 1.743 | 0.533 | air |  |
| 7 | -5.139 | 0.087 | 1.8467 / 23.78 | element 4 |
| 8 | 3.837 | 0.61 | air |  |
| 9 | -2.881 | 0.338 | 1.64 / 60.08 | element 5 |
| 10 | -7.4 | 0.093 | air |  |
| 11 | -4.021 | 0.388 | 1.5174 / 52.43 | element 6 |
| 12 | -2.262 | d12 | air |  |
| 13 | 45.381 | 0.221 | 1.8 / 29.84 | element 7 |
| 14 | -7.206 | 0.01 | air |  |
| 15 | 4.682 | 0.234 | 1.7995 / 42.22 | element 8 |
| 16 | 37.514 | d16 | air |  |
| 17 | -18.133 | 0.067 | 1.7174 / 29.52 | element 9 |
| 18 | 9.238 | 0.034 | air |  |
| 19 | 5.246 | 0.165 | 1.7725 / 49.6 | element 10 |
| 20 | -6.944 | d20 | air |  |
| 21 | 2.161 | 0.311 | 1.5407 / 47.23 | element 11 |
| 22 | 1.489 | 0.153 | air |  |
| 23 | 25.255 | 0.167 | 1.5891 / 61.14 | element 12 |
| 24 | -3.738 | 0.129 | air |  |
| 25 | -1.373 | 0.071 | 1.801 / 34.97 | element 13 |
| 26 | 2.968 | 0.363 | 1.497 / 81.54 | element 14 |
| 27 | -2.124 | 0.01 | air |  |
| 28 | 5.858 | 0.477 | 1.497 / 81.54 | element 15 |
| 29 | -1.832 | d29 | air |  |
| 30 | 3.783 | 0.36 | 1.5163 / 64.14 | element 16 |
| 31 | -5.782 | 0.919 | air |  |
| 32 | infinity | 1.531 | 1.5168 / 64.2 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.01 | mm | 0.00804 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.01 | mm | 0.00804 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.94 | mm | 0.00776 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.89375), `bf_2` (calculated 1.8789), `bf_3` (calculated 1.87042). The patent means
  something else, or the number was misread.
