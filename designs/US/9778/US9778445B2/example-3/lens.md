# Zoom lens, 25 elements, 13.16 to 476.753 mm, f/2.45 to 7.13

- lens: US9778445B2/example-3
- source: US9778445B2
- example: Example 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.16 to 476.753
- f_number: 2.45 to 7.13
- half_field_deg: 26 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 25 elements with spherical surfaces only. The focal length is 13.16 to
476.753 mm at f/2.45 to 7.13, with a half field of 26 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 13.16 | 2.45 | 26 | 3.587 | 84.552 | 3 | 47.758 |
| 2 | 65.756 | 4.08 | 5 | 51.335 | 36.804 | 21.715 | 29.043 |
| 3 | 476.753 | 7.13 | 0.7 | 85.677 | 2.462 | 48.091 | 2.667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.87887 | 2.418 | 1.50001 / 73.91 | element 1 |
| 2 | 52.93674 | 15.832 | 1.497 / 81.54 | element 2 |
| 3 | 1078.00597 | 0.954 | air |  |
| 4 | 79.44116 | 2.014 | 1.83714 / 39.36 | element 3 |
| 5 | 48.49353 | 11.785 | 1.497 / 81.54 | element 4 |
| 6 | 6074.67193 | 0.758 | air |  |
| 7 | -5801.1316 | 2 | 1.497 / 81.54 | element 5 |
| 8 | 242.11765 | d8 | air |  |
| 9 | -171.05762 | 1.691 | 1.73004 / 55 | element 6 |
| 10 | 62.64558 | 2.341 | air |  |
| 11 | -94.51213 | 1 | 1.71299 / 53.87 | element 7 |
| 12 | 72.01444 | 1 | air |  |
| 13 | 27.44271 | 5.039 | 1.95001 / 18.37 | element 8 |
| 14 | 64.88904 | 1.241 | 1.79019 / 41.51 | element 9 |
| 15 | 25.99552 | 3.998 | air |  |
| 16 | -86.19512 | 0.8 | 1.70936 / 55.6 | element 10 |
| 17 | 81.96521 | d17 | air |  |
| 18 | 167.01058 | 2.982 | 1.80001 / 48 | element 11 |
| 19 | -52.94757 | 0.1 | air |  |
| 20 | -52.94757 | 0.823 | 1.79719 / 41.34 | element 12 |
| 21 | -72.93886 | 8.838 | air |  |
| 22 | 61.83946 | 2.01 | 1.7177 / 55.62 | element 13 |
| 23 | -32.38593 | 1.356 | 1.89498 / 23.97 | element 14 |
| 24 | -102.93667 | 3 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | -50.18296 | 0.81 | 1.87658 / 40.15 | element 15 |
| 27 | 15.0908 | 1.655 | 2.00001 / 25.62 | element 16 |
| 28 | 40.29609 | d28 | air |  |
| 29 | 23.63938 | 5.38 | 1.497 / 81.54 | element 17 |
| 30 | -110.61381 | 0.27 | air |  |
| 31 | 34.41765 | 1.215 | 1.79529 / 48.23 | element 18 |
| 32 | 16.48881 | 6.877 | 1.51387 / 71.96 | element 19 |
| 33 | -33.44173 | 0.284 | air |  |
| 34 | -29.37505 | 0.8 | 1.79653 / 47.52 | element 20 |
| 35 | 22.49067 | 3.393 | 1.53837 / 74.1 | element 21 |
| 36 | -74.14385 | 0.1 | air |  |
| 37 | 41.49434 | 4.178 | 1.6202 / 60.65 | element 22 |
| 38 | -26.18224 | 0.8 | 1.79731 / 48.27 | element 23 |
| 39 | -102.43969 | 10 | air |  |
| 40 | -140.73949 | 0.8 | 1.79918 / 48.08 | element 24 |
| 41 | 9.65709 | 3.332 | 1.7226 / 28.87 | element 25 |
| 42 | 897.46882 | 5 | air |  |
| 43 | infinity | 4 | 1.51633 / 64.14 |  |
| 44 | infinity | 12.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.16 | mm | 0.0526 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 65.756 | mm | 0.263 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 476.753 | mm | 1.91 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
