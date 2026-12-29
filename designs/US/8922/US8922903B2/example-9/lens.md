# Zoom lens, 14 elements, 1 to 1.7 mm, f/2.21 to 2.83

- lens: US8922903B2/example-9
- source: US8922903B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.21 to 2.83
- half_field_deg: 12.45 to 7.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.21 to 2.83, with a half field of 12.45 to 7.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d17 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.21 | 12.45 | 0.5726 | 0.0998 | 0.3747 | 0.0244 | 0.1278 | -0.000013 |
| 2 | 1.304 | 2.46 | 9.5 | 0.3167 | 0.2352 | 0.3924 | 0.0922 | 0.1629 | -0.000086 |
| 3 | 1.7 | 2.83 | 7.3 | 0.077 | 0.3502 | 0.2866 | 0.2503 | 0.2352 | -0.000018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.24 | 0.1351 | 1.8061 / 33.27 | element 1 |
| 2 | 10.957 | 0.3698 | air |  |
| 3 | 6.9015 | 0.0298 | 1.7725 / 49.6 | element 2 |
| 4 | 0.7109 | 0.0767 | air |  |
| 5 | -1.2524 | 0.0388 | 1.72342 / 37.95 | element 3 |
| 6 | 5.8022 | d6 | air |  |
| 7 | infinity | 0.0426 | 1.60342 / 38.03 | element 4 |
| 8 | 0.6065 | 0.1239 | 1.618 / 63.33 | element 5 |
| 9 | -1.2497 | 0.0028 | air |  |
| 10 | 1.8075 | 0.0603 | 1.6968 / 55.53 | element 6 |
| 11 | -3.858 | d11 | air |  |
| 12 | -0.8744 | 0.0299 | 1.60342 / 38.03 | element 7 |
| 13 | -20.801 | 0.0383 | air |  |
| 14 | 2.4173 | 0.0626 | 1.62041 / 60.29 | element 8 |
| 15 | -2.4173 | d15 | air |  |
| 16 | 1.0715 | 0.061 | 1.497 / 81.54 | element 9 |
| 17 | -2.5246 | d17 | air |  |
| 18 | 1.5341 | 0.0854 | 1.8 / 29.84 | element 10 |
| 19 | -0.6905 | 0.0427 | 1.53172 / 48.84 | element 11 |
| 20 | 0.4145 | 0.139 | air |  |
| 21 | -0.3742 | 0.0285 | 1.74 / 28.3 | element 12 |
| 22 | 0.6129 | 0.1553 | 1.62299 / 58.16 | element 13 |
| 23 | -0.5052 | d23 | air |  |
| 24 | 0.8528 | 0.0865 | 1.80518 / 25.42 | element 14 |
| 25 | -9.3214 | 0.2907 | air |  |
| 26 | infinity | 0.4269 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.572 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.572 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.572 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
