# Zoom lens, 20 elements, 10 to 15 mm, f/2.51 to 3

- lens: US9599801B2/example-2
- source: US9599801B2
- example: Example 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10 to 15
- f_number: 2.51 to 3
- half_field_deg: 40.8 to 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 20 elements with spherical surfaces only. The focal length is 10 to 15 mm at
f/2.51 to 3, with a half field of 40.8 to 29.9 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d19 | d24 | d26 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.51 | 40.8 | 23.299 | 43.063 | 3.02 | 0.405 |
| 2 | 11.5 | 2.6 | 36.9 | 15.417 | 39.428 | 9.326 | 5.616 |
| 3 | 13 | 2.7 | 33.6 | 9.781 | 34.377 | 15.526 | 10.102 |
| 4 | 15 | 3 | 29.9 | 4.624 | 26.341 | 22.691 | 16.131 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.653 | 8.669 | 1.59551 / 39.24 | element 1 |
| 2 | 114.132 | 0.227 | air |  |
| 3 | 39.824 | 1.963 | 1.7725 / 49.6 | element 2 |
| 4 | 22.847 | 6.922 | air |  |
| 5 | 45.943 | 1.661 | 1.7725 / 49.6 | element 3 |
| 6 | 21.397 | 7.533 | air |  |
| 7 | infinity | 1.397 | 1.90366 / 31.31 | element 4 |
| 8 | 29.158 | 11.568 | air |  |
| 9 | 91.536 | 1.51 | 1.80518 / 25.42 | element 5 |
| 10 | 29.977 | 10.331 | 1.6134 / 44.27 | element 6 |
| 11 | -41.596 | 0.192 | air |  |
| 12 | 560.244 | 1.359 | 1.6968 / 55.53 | element 7 |
| 13 | 67.172 | 10.576 | air |  |
| 14 | -268.522 | 5.653 | 1.51742 / 52.43 | element 8 |
| 15 | -31.314 | 3.765 | air |  |
| 16 | -40.761 | 3.149 | 1.48749 / 70.24 | element 9 |
| 17 | -28.809 | 0.234 | air |  |
| 18 | -40.05 | 1.095 | 1.59282 / 68.62 | element 10 |
| 19 | 53.556 | d19 | air |  |
| 20 | 610.86 | 1.246 | 1.59282 / 68.62 | element 11 |
| 21 | 38.795 | 4.879 | 1.57501 / 41.5 | element 12 |
| 22 | -90.838 | 5.635 | air |  |
| 23 | 47.803 | 2.278 | 1.6727 / 32.1 | element 13 |
| 24 | 134.303 | d24 | air |  |
| 25 | 59.352 | 3.301 | 1.48749 / 70.24 | element 14 |
| 26 | -156.456 | d26 | air |  |
| 27 | -95.323 | 0.831 | 1.83481 / 42.72 | element 15 |
| 28 | 21.394 | 0.014 | air |  |
| 29 | 21.526 | 7.57 | 1.48749 / 70.24 | element 16 |
| 30 | -14.251 | 0.018 | air |  |
| 31 | -14.195 | 3.471 | 1.804 / 46.58 | element 17 |
| 32 | 79.977 | 4.715 | 1.48749 / 70.24 | element 18 |
| 33 | -27.461 | 3.668 | air |  |
| 34 | 353.489 | 7.987 | 1.497 / 81.61 | element 19 |
| 35 | -25.739 | d35 | air |  |
| 36 | 64.802 | 3.595 | 1.497 / 81.61 | element 20 |
| 37 | -209.584 | 10 | air |  |
| 38 | infinity | 52 | 1.51633 / 64.14 |  |
| 39 | infinity | 3 | 1.50847 / 61.19 |  |
| 40 | infinity | 3.74 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 15 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
