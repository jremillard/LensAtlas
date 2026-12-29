# Zoom lens, 19 elements, 10 to 15 mm, f/2.51 to 2.83

- lens: US9599801B2/example-1
- source: US9599801B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10 to 15
- f_number: 2.51 to 2.83
- half_field_deg: 40.8 to 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 19 elements with spherical surfaces only. The focal length is 10 to 15 mm at
f/2.51 to 2.83, with a half field of 40.8 to 29.8 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d22 | d24 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.51 | 40.8 | 18.708 | 41.35 | 1.507 | 0.377 |
| 2 | 11.5 | 2.58 | 36.9 | 12.206 | 35.194 | 9.935 | 4.608 |
| 3 | 13 | 2.66 | 33.5 | 7.641 | 28.048 | 17.689 | 8.564 |
| 4 | 15 | 2.83 | 29.8 | 3.472 | 17.947 | 26.386 | 14.136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.377 | 8.997 | 1.6134 / 44.27 | element 1 |
| 2 | 121.675 | 0.15 | air |  |
| 3 | 36.548 | 1.959 | 1.7725 / 49.6 | element 2 |
| 4 | 22.301 | 6.323 | air |  |
| 5 | 43.72 | 1.658 | 1.7725 / 49.6 | element 3 |
| 6 | 20.552 | 7.318 | air |  |
| 7 | -524.574 | 1.394 | 1.90366 / 31.31 | element 4 |
| 8 | 22.776 | 8.509 | air |  |
| 9 | 35.841 | 1.507 | 1.84666 / 23.78 | element 5 |
| 10 | 22.834 | 12.669 | 1.6134 / 44.27 | element 6 |
| 11 | -38.323 | 1.492 | air |  |
| 12 | 202.512 | 1.356 | 1.804 / 46.58 | element 7 |
| 13 | 42.301 | 6.956 | air |  |
| 14 | -179.999 | 6.09 | 1.51742 / 52.43 | element 8 |
| 15 | -24.344 | 0.151 | air |  |
| 16 | -38.955 | 1.206 | 1.61272 / 58.72 | element 9 |
| 17 | 54.193 | d17 | air |  |
| 18 | -260.474 | 1.206 | 1.618 / 63.33 | element 10 |
| 19 | 29.757 | 6.193 | 1.58144 / 40.75 | element 11 |
| 20 | -60.48 | 8.747 | air |  |
| 21 | 44.39 | 2.968 | 1.62004 / 36.26 | element 12 |
| 22 | 323.158 | d22 | air |  |
| 23 | 74.215 | 2.169 | 1.48749 / 70.24 | element 13 |
| 24 | -165.892 | d24 | air |  |
| 25 | -93.815 | 0.84 | 1.83481 / 42.72 | element 14 |
| 26 | 16.996 | 0.008 | air |  |
| 27 | 17.059 | 7.992 | 1.52249 / 59.83 | element 15 |
| 28 | -11.86 | 0.074 | air |  |
| 29 | -11.735 | 1.884 | 1.804 / 46.58 | element 16 |
| 30 | 88.604 | 5.036 | 1.497 / 81.54 | element 17 |
| 31 | -26.323 | 1.911 | air |  |
| 32 | 936.384 | 6.781 | 1.497 / 81.54 | element 18 |
| 33 | -20.946 | d33 | air |  |
| 34 | 83.725 | 3.286 | 1.48749 / 70.24 | element 19 |
| 35 | -136.141 | 10 | air |  |
| 36 | infinity | 52 | 1.51633 / 64.14 |  |
| 37 | infinity | 3 | 1.50847 / 61.19 |  |
| 38 | infinity | 3.617 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 49.9 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 49.9 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 49.9 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 15 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 49.9 | mm | 0.2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
