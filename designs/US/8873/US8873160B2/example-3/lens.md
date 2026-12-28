# Telephoto lens, 13 elements, 65.91 mm, f/3.11

- lens: US8873160B2/example-3
- source: US8873160B2
- example: Example 3, TABLE-US-00008 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.91
- f_number: 3.11
- half_field_deg: 9.47
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Imaging Corp. from the patent "Taking lens system and image pickup
apparatus using the same". It has 13 elements with spherical surfaces only. The focal length is
65.91 mm at f/3.11, with a half field of 9.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.12 | 4.5 | 1.66725 / 47.37 | element 1 |
| 2 | -38.005 | 0.1 | air |  |
| 3 | 66.243 | 3.59 | 1.63406 / 57.95 | element 2 |
| 4 | -103.232 | 1.3 | air |  |
| 5 | -39.947 | 1.6 | 1.87823 / 37.39 | element 3 |
| 6 | -265.288 | 0.1 | air |  |
| 7 | 25.464 | 4.06 | 1.488 / 70.2 | element 4 |
| 8 | -203.232 | 2.81 | air |  |
| 9 | -80.026 | 1.2 | 1.73089 / 54.45 | element 5 |
| 10 | 16.544 | 3.02 | air |  |
| 11 | -55.279 | 1.2 | 1.64209 / 33.33 | element 6 |
| 12 | 15.66 | 3.07 | 1.8613 / 33.03 | element 7 |
| 13 | -74.942 | 5.01 | air |  |
| 14 | infinity | 8 | air | stop |
| 15 | 71.138 | 2.96 | 1.488 / 70.2 | element 8 |
| 16 | -63.595 | 0.1 | air |  |
| 17 | 117.51 | 4 | 1.68743 / 56.22 | element 9 |
| 18 | -15.265 | 1.2 | 1.85801 / 27.46 | element 10 |
| 19 | -32.758 | 0.1 | air |  |
| 20 | 39.116 | 1.2 | 1.60188 / 60.4 | element 11 |
| 21 | 14.742 | 26.28 | air |  |
| 22 | -25.495 | 1.2 | 1.49563 / 69.29 | element 12 |
| 23 | 40 | 4.5 | 1.83692 / 43.46 | element 13 |
| 24 | -36.907 | 19.47 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.91 | mm | 0.264 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 19.468 | mm | 0.0779 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.475 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
