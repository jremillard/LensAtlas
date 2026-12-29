# Zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.82

- lens: US8922903B2/example-11
- source: US8922903B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 2.82
- half_field_deg: 12.5 to 7.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 2.82, with a half field of 12.5 to 7.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 12.5 | 0.5857 | 0.0847 | 0.424 | 0.0653 | 0.1267 | 0.000142 |
| 2 | 1.304 | 2.44 | 9.55 | 0.3149 | 0.2231 | 0.443 | 0.1327 | 0.1727 | 0.000168 |
| 3 | 1.7 | 2.82 | 7.35 | 0.0801 | 0.3392 | 0.2924 | 0.2768 | 0.298 | 0.000112 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0496 | 0.1357 | 1.8061 / 33.27 | element 1 |
| 2 | 41.1193 | 0.1747 | air |  |
| 3 | 7.2721 | 0.0429 | 1.65844 / 50.88 | element 2 |
| 4 | 0.7193 | 0.0857 | air |  |
| 5 | -1.3534 | 0.0257 | 1.72342 / 37.95 | element 3 |
| 6 | 1.9501 | d6 | air |  |
| 7 | -9.1459 | 0.0334 | 1.60342 / 38.03 | element 4 |
| 8 | 0.6413 | 0.1868 | 1.618 / 63.33 | element 5 |
| 9 | -1.1448 | 0.0028 | air |  |
| 10 | 1.3607 | 0.0658 | 1.6968 / 55.53 | element 6 |
| 11 | -28.5952 | d11 | air |  |
| 12 | -1.02 | 0.0258 | 1.72342 / 37.95 | element 7 |
| 13 | -2.9413 | 0.0557 | 1.497 / 81.54 | element 8 |
| 14 | -1.4262 | d14 | air |  |
| 15 | 0.8889 | 0.1143 | 1.497 / 81.54 | element 9 |
| 16 | -9.3303 | d16 | air |  |
| 17 | 1.1465 | 0.0858 | 1.8 / 29.84 | element 10 |
| 18 | -0.6821 | 0.0571 | 1.53172 / 48.84 | element 11 |
| 19 | 0.3993 | 0.1308 | air |  |
| 20 | -0.3629 | 0.0192 | 1.7552 / 27.51 | element 12 |
| 21 | 0.6311 | 0.1571 | 1.62041 / 60.29 | element 13 |
| 22 | -0.473 | d22 | air |  |
| 23 | 0.9027 | 0.1 | 1.74 / 28.3 | element 14 |
| 24 | -3.6047 | 0.2861 | air |  |
| 25 | infinity | 0.4289 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.569 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.569 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.569 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
