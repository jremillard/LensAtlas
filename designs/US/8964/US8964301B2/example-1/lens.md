# Zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.57

- lens: US8964301B2/example-1
- source: US8964301B2
- example: Example 1, TABLE-US-00001 in text.md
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

| position | focal length | F-number | half field (deg) | d12 | d16 | d18 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | not given | 0.863 | 2.967 | 0.375 | 0.026 | -0.044059 |
| 2 | 1.19 | 2.39 | not given | 0.43 | 2.346 | 1.175 | 0.279 | -0.062042 |
| 3 | 1.29 | 2.57 | not given | 0.276 | 2.008 | 1.546 | 0.399 | -0.072769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.079 | 0.575 | 1.7725 / 49.6 | element 1 |
| 2 | 11.07 | 0.01 | air |  |
| 3 | 3.187 | 0.13 | 1.7725 / 49.6 | element 2 |
| 4 | 1.568 | 0.542 | air |  |
| 5 | 5.365 | 0.109 | 1.7725 / 49.6 | element 3 |
| 6 | 1.919 | 0.522 | air |  |
| 7 | -4.262 | 0.088 | 1.8467 / 23.78 | element 4 |
| 8 | 4.262 | 0.769 | air |  |
| 9 | -2.883 | 0.105 | 1.6204 / 60.29 | element 5 |
| 10 | -5.244 | 0.112 | air |  |
| 11 | -2.949 | 0.34 | 1.5955 / 39.24 | element 6 |
| 12 | -2.198 | d12 | air |  |
| 13 | infinity | 0.262 | 1.834 / 37.16 | element 7 |
| 14 | -5.34 | 0.01 | air |  |
| 15 | 4.059 | 0.263 | 1.7725 / 49.6 | element 8 |
| 16 | 16.684 | d16 | air |  |
| 17 | 5.817 | 0.2 | 1.4875 / 70.23 | element 9 |
| 18 | -6.835 | d18 | air |  |
| 19 | 2.269 | 0.2 | 1.5317 / 48.84 | element 10 |
| 20 | 1.471 | 0.157 | air |  |
| 21 | 17.174 | 0.194 | 1.4875 / 70.23 | element 11 |
| 22 | -2.725 | 0.102 | air |  |
| 23 | -1.348 | 0.067 | 1.8061 / 33.27 | element 12 |
| 24 | 2.667 | 0.389 | 1.497 / 81.54 | element 13 |
| 25 | -2.048 | 0.195 | air |  |
| 26 | 7.636 | 0.526 | 1.4875 / 70.23 | element 14 |
| 27 | -1.8 | d27 | air |  |
| 28 | 4.437 | 0.347 | 1.5168 / 64.2 | element 15 |
| 29 | -6.015 | 0.987 | air |  |
| 30 | infinity | 1.559 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.01 | mm | 0.00804 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.01 | mm | 0.00804 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.01 | mm | 0.00804 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.97076), `bf_2` (calculated 1.95278), `bf_3` (calculated 1.94205). The patent means
  something else, or the number was misread.
