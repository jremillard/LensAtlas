# Zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.63

- lens: US8964301B2/example-2
- source: US8964301B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.29
- f_number: 2 to 2.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.29
mm at f/2 to 2.63. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d16 | d18 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | 0.848 | 3.124 | 0.204 | 0.026 | -0.03342 |
| 2 | 1.19 | 2.43 | not given | 0.365 | 2.566 | 1.027 | 0.244 | -0.047775 |
| 3 | 1.29 | 2.63 | not given | 0.188 | 2.253 | 1.425 | 0.336 | -0.056124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.11 | 0.568 | 1.7725 / 49.6 | element 1 |
| 2 | 11.255 | 0.01 | air |  |
| 3 | 3.081 | 0.114 | 1.7725 / 49.6 | element 2 |
| 4 | 1.579 | 0.545 | air |  |
| 5 | 5.425 | 0.109 | 1.7725 / 49.6 | element 3 |
| 6 | 2.008 | 0.494 | air |  |
| 7 | -4.671 | 0.088 | 1.8467 / 23.78 | element 4 |
| 8 | 3.97 | 0.832 | air |  |
| 9 | -2.204 | 0.099 | 1.618 / 63.33 | element 5 |
| 10 | 11.273 | 0.01 | air |  |
| 11 | 10.929 | 0.586 | 1.5182 / 58.9 | element 6 |
| 12 | -2.123 | d12 | air |  |
| 13 | -87.319 | 0.248 | 1.834 / 37.16 | element 7 |
| 14 | -5.951 | 0.038 | air |  |
| 15 | 4.07 | 0.274 | 1.788 / 47.37 | element 8 |
| 16 | 28.959 | d16 | air |  |
| 17 | 6.234 | 0.149 | 1.4875 / 70.23 | element 9 |
| 18 | -7.312 | d18 | air |  |
| 19 | 2.266 | 0.152 | 1.5955 / 39.24 | element 10 |
| 20 | 1.495 | 0.15 | air |  |
| 21 | 18.187 | 0.174 | 1.5163 / 64.14 | element 11 |
| 22 | -3.469 | 0.121 | air |  |
| 23 | -1.319 | 0.07 | 1.8061 / 33.27 | element 12 |
| 24 | 3.119 | 0.406 | 1.497 / 81.54 | element 13 |
| 25 | -1.92 | 0.115 | air |  |
| 26 | 7.715 | 0.505 | 1.4875 / 70.23 | element 14 |
| 27 | -1.85 | d27 | air |  |
| 28 | 4.552 | 0.374 | 1.5163 / 64.14 | element 15 |
| 29 | -4.927 | 0.987 | air |  |
| 30 | infinity | 1.558 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.01 | mm | 0.00804 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.01 | mm | 0.00804 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.01 | mm | 0.00804 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.98074), `bf_2` (calculated 1.96639), `bf_3` (calculated 1.95804). The patent means
  something else, or the number was misread.
