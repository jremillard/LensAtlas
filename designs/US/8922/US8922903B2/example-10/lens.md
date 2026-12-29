# Zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.95

- lens: US8922903B2/example-10
- source: US8922903B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 2.95
- half_field_deg: 12.55 to 7.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 2.95, with a half field of 12.55 to 7.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 12.55 | 0.5628 | 0.1018 | 0.5401 | 0.0209 | 0.1283 | -0.000109 |
| 2 | 1.304 | 2.46 | 9.55 | 0.3013 | 0.1937 | 0.5203 | 0.159 | 0.1796 | -0.000115 |
| 3 | 1.7 | 2.95 | 7.35 | 0.0877 | 0.2291 | 0.3564 | 0.3857 | 0.295 | -0.000094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8593 | 0.1359 | 1.8061 / 33.27 | element 1 |
| 2 | 8.1692 | 0.1591 | air |  |
| 3 | 5.9126 | 0.0429 | 1.65844 / 50.88 | element 2 |
| 4 | 0.5848 | 0.0922 | air |  |
| 5 | -1.2483 | 0.0257 | 1.72342 / 37.95 | element 3 |
| 6 | 1.9907 | d6 | air |  |
| 7 | -2.882 | 0.0319 | 1.60342 / 38.03 | element 4 |
| 8 | 0.679 | 0.1336 | 1.618 / 63.33 | element 5 |
| 9 | -0.8973 | 0.0028 | air |  |
| 10 | 1.0606 | 0.065 | 1.713 / 53.87 | element 6 |
| 11 | 6.013 | d11 | air |  |
| 12 | -0.8459 | 0.0268 | 1.72342 / 37.95 | element 7 |
| 13 | -8.2695 | 0.0723 | 1.497 / 81.54 | element 8 |
| 14 | -1.0391 | d14 | air |  |
| 15 | 1.2046 | 0.0628 | 1.48749 / 70.23 | element 9 |
| 16 | -2.7628 | d16 | air |  |
| 17 | 1.0533 | 0.0783 | 1.8 / 29.84 | element 10 |
| 18 | -1.9106 | 0.073 | air |  |
| 19 | -1.8814 | 0.0234 | 1.51742 / 52.43 | element 11 |
| 20 | 0.4377 | 0.1042 | air |  |
| 21 | -0.4175 | 0.0194 | 1.7552 / 27.51 | element 12 |
| 22 | 0.7492 | 0.1574 | 1.62041 / 60.29 | element 13 |
| 23 | -0.5433 | d23 | air |  |
| 24 | 1.3144 | 0.098 | 1.74 / 28.3 | element 14 |
| 25 | -1.6688 | 0.2821 | air |  |
| 26 | infinity | 0.4296 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.565 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.565 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.565 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
