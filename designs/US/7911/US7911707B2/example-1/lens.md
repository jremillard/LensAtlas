# Zoom lens, 16 elements, 16.48 to 33.95 mm, f/2.91

- lens: US7911707B2/example-1
- source: US7911707B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.91
- half_field_deg: 52.7 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 16 elements with spherical surfaces only. The focal length is 16.48 to 33.95 mm at
f/2.91, with a half field of 52.7 to 32.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.91 | 52.7 | 31.47 | 0.93 | 13.04 | 40.180205 |
| 2 | 24 | 2.91 | 42.03 | 12.74 | 4.95 | 9.02 | 48.939641 |
| 3 | 33.95 | 2.91 | 32.51 | 2.1 | 10.14 | 3.83 | 59.99711 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2220.533 | 2.3 | 1.7725 / 49.6 | element 1 |
| 2 | 26.387 | 9.42 | air |  |
| 3 | 190.551 | 1.8 | 1.7725 / 49.6 | element 2 |
| 4 | 29.275 | 0.16 | 1.5164 / 52.2 | element 3 |
| 5 | 35.655 | 6.16 | air |  |
| 6 | -667.284 | 1.6 | 1.83481 / 42.7 | element 4 |
| 7 | 117.224 | 0.15 | air |  |
| 8 | 45.216 | 4.5 | 1.76182 / 26.5 | element 5 |
| 9 | 566.327 | d9 | air |  |
| 10 | 55.622 | 1.3 | 1.77071 / 23 | element 6 |
| 11 | 24.529 | 6.2 | 1.56732 / 42.8 | element 7 |
| 12 | -66.392 | 5.2 | air |  |
| 13 | 35.407 | 4.8 | 1.48749 / 70.2 | element 8 |
| 14 | -80.072 | d14 | air |  |
| 15 | infinity | 1.9 | air | stop |
| 16 | 154.396 | 1.4 | 1.883 / 40.8 | element 9 |
| 17 | 53.144 | 2.8 | air |  |
| 18 | -35.031 | 1.1 | 1.72 / 42 | element 10 |
| 19 | 21.873 | 5.5 | 1.77071 / 23 | element 11 |
| 20 | -168.555 | d20 | air |  |
| 21 | 95.194 | 8.5 | 1.497 / 81.5 | element 12 |
| 22 | -18.837 | 1.2 | 1.80518 / 25.4 | element 13 |
| 23 | -32.131 | 0.2 | air |  |
| 24 | 84.942 | 1.2 | 1.834 / 37.2 | element 14 |
| 25 | 25.051 | 6.95 | 1.497 / 81.5 | element 15 |
| 26 | -887.086 | 0.2 | air |  |
| 27 | 164.674 | 3.9 | 1.58313 / 59.4 | element 16 |
| 28 | -63.133 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.19 | mm | 0.161 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.95 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.02 | mm | 0.24 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
