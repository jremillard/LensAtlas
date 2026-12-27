# Zoom lens, 8 elements, 39.316 to 144.834 mm, f/6.08 to 13.35

- lens: US7006302B2/example-2
- source: US7006302B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.316 to 144.834
- f_number: 6.08 to 13.35
- half_field_deg: 28.18 to 8.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements with spherical surfaces only. The focal length is 39.316 to
144.834 mm at f/6.08 to 13.35, with a half field of 28.18 to 8.31 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.316 | 6.08 | 28.183 | 2.84 | 11.33 | 7.92 |
| 2 | 101.889 | 10.19 | 11.655 | 13.62 | 4.11 | 32.24 |
| 3 | 144.834 | 13.35 | 8.31 | 15.87 | 2.22 | 48.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.918 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 13.132 | 0.2 | air |  |
| 3 | 13.355 | 3.51 | 1.497 / 81.54 | element 2 |
| 4 | 132.316 | d4 | air |  |
| 5 | -17.623 | 0.9 | 1.7859 / 44.2 | element 3 |
| 6 | 11.833 | 2.84 | 1.62004 / 36.26 | element 4 |
| 7 | -15.558 | 0.9 | air |  |
| 8 | infinity | 3.56 | air | stop |
| 9 | infinity | 3.45 | air |  |
| 10 | -81.815 | 1.71 | 1.52542 / 55.78 | element 5 |
| 11 | -48.532 | 2.37 | air |  |
| 12 | 27.445 | 3.85 | 1.48749 / 70.23 | element 6 |
| 13 | -21.433 | d13 | air |  |
| 14 | -11.632 | 2.19 | 1.52542 / 55.78 | element 7 |
| 15 | -12.926 | 0.65 | air |  |
| 16 | -12.196 | 1.5 | 1.7725 / 49.6 | element 8 |
| 17 | 381.564 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.316 | mm | 0.157 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 101.889 | mm | 0.408 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 144.834 | mm | 0.579 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
