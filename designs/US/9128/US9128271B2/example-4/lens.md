# Wide-angle lens, 17 elements, 0.99 mm, f/2.7

- lens: US9128271B2/example-4
- source: US9128271B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.99
- f_number: 2.7
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging
apparatus using it". It has 17 elements with spherical surfaces only. The focal length is 0.99 mm at
f/2.7, with a half field of 48.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1026 | 0.5 | 1.83481 / 42.73 | element 1 |
| 2 | 5.6684 | 0.01 | air |  |
| 3 | 2.2042 | 0.09 | 1.834 / 37.16 | element 2 |
| 4 | 1.1868 | 0.38 | air |  |
| 5 | 2.0789 | 0.07 | 1.834 / 37.16 | element 3 |
| 6 | 0.9962 | 0.51 | air |  |
| 7 | -14.9158 | 0.17 | 1.834 / 37.16 | element 4 |
| 8 | 1.2534 | 0.25 | air |  |
| 9 | 16.0813 | 0.27 | 1.69895 / 30.13 | element 5 |
| 10 | -3.0173 | 0.03 | air |  |
| 11 | 4.6146 | 0.9 | 1.48749 / 70.23 | element 6 |
| 12 | -0.955 | 0.07 | 1.85026 / 32.27 | element 7 |
| 13 | -1.2115 | 0.39 | air |  |
| 14 | -2.0124 | 0.2 | 1.48749 / 70.23 | element 8 |
| 15 | -1.2795 | 0.17 | air |  |
| 16 | infinity | 0.18 | air | stop |
| 17 | -1.1402 | 0.06 | 1.54814 / 45.79 | element 9 |
| 18 | 2.048 | 0.43 | 1.84661 / 23.78 | element 10 |
| 19 | -2.2137 | 0.3 | air |  |
| 20 | -4.3271 | 0.25 | 1.497 / 81.54 | element 11 |
| 21 | -1.0765 | 0.06 | 1.84661 / 23.78 | element 12 |
| 22 | -1.7633 | 0.03 | air |  |
| 23 | 3.9009 | 0.31 | 1.497 / 81.54 | element 13 |
| 24 | -1.6068 | 0.06 | 1.84661 / 23.78 | element 14 |
| 25 | -3.9561 | 0.07 | air |  |
| 26 | 2.7328 | 0.06 | 1.84661 / 23.78 | element 15 |
| 27 | 1.532 | 0.19 | air |  |
| 28 | 3.2436 | 0.56 | 1.61272 / 58.72 | element 16 |
| 29 | -1.231 | 0.15 | 1.90366 / 31.32 | element 17 |
| 30 | -2.5333 | 0.3 | air |  |
| 31 | infinity | 0.14 | 1.51632 / 64 |  |
| 32 | infinity | 1.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.99 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
