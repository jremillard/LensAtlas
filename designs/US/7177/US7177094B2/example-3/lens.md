# Zoom lens, 9 elements, 6.008 to 14.497 mm, f/2.82 to 4.44

- lens: US7177094B2/example-3
- source: US7177094B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.008 to 14.497
- f_number: 2.82 to 4.44
- half_field_deg: 16.35 to 6.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements with spherical surfaces only. The focal length is 6.008 to 14.497 mm at
f/2.82 to 4.44, with a half field of 16.35 to 6.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.00765 | 2.819 | 16.35 | 14.09558 | 1.40013 | 5.11617 |
| 2 | 9.3316 | 3.5028 | 10.6 | 6.85361 | 6.67003 | 7.07754 |
| 3 | 14.4972 | 4.4438 | 6.95 | 1.49984 | 5.5495 | 13.56271 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4212 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 8.6018 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.5 | air |  |
| 5 | 62.7612 | 1 | 1.7432 / 49.34 | element 2 |
| 6 | 6.4831 | 0.8 | air |  |
| 7 | 9.0709 | 2 | 1.72825 / 28.46 | element 3 |
| 8 | 107.5707 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.3123 | 0.7 | 1.84666 / 23.78 | element 4 |
| 11 | 7 | 2 | 1.58313 / 59.38 | element 5 |
| 12 | -25.6683 | d12 | air |  |
| 13 | 4.7382 | 2.5 | 1.8061 / 40.92 | element 6 |
| 14 | 3.4603 | 0.93 | air |  |
| 15 | 7.8166 | 2 | 1.48749 / 70.23 | element 7 |
| 16 | -7.2953 | 0.7 | 1.834 / 37.16 | element 8 |
| 17 | -69.1622 | d17 | air |  |
| 18 | 220.1623 | 1.8 | 1.51633 / 64.14 | element 9 |
| 19 | -14.8379 | 0.66 | air |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00765 | mm | 0.024 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.3316 | mm | 0.0373 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.4972 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
