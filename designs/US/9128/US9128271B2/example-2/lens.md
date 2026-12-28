# Wide-angle lens, 16 elements, 1 mm, f/2.7

- lens: US9128271B2/example-2
- source: US9128271B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.7
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging
apparatus using it". It has 16 elements with spherical surfaces only. The focal length is 1 mm at
f/2.7, with a half field of 48.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6181 | 0.47 | 1.83481 / 42.73 | element 1 |
| 2 | 6.2625 | 0.01 | air |  |
| 3 | 2.2509 | 0.17 | 1.834 / 37.16 | element 2 |
| 4 | 1.1452 | 0.4 | air |  |
| 5 | 1.9944 | 0.06 | 1.834 / 37.16 | element 3 |
| 6 | 1.0119 | 0.47 | air |  |
| 7 | 38.8464 | 0.06 | 1.834 / 37.16 | element 4 |
| 8 | 1.5289 | 0.23 | air |  |
| 9 | 3964.3568 | 0.54 | 1.8 / 29.84 | element 5 |
| 10 | -3.1807 | 0.01 | air |  |
| 11 | 7.1864 | 0.85 | 1.48749 / 70.23 | element 6 |
| 12 | -0.9088 | 0.06 | 1.85026 / 32.27 | element 7 |
| 13 | -1.1993 | 0.07 | air |  |
| 14 | -2.0523 | 0.9 | 1.48749 / 70.23 | element 8 |
| 15 | -1.3262 | 0.09 | air |  |
| 16 | infinity | 0.19 | air | stop |
| 17 | -1.1482 | 0.06 | 1.54072 / 47.23 | element 9 |
| 18 | 2.0648 | 0.23 | 1.84661 / 23.78 | element 10 |
| 19 | -3.8228 | 0.48 | air |  |
| 20 | -10.1207 | 0.25 | 1.497 / 81.54 | element 11 |
| 21 | -1.8924 | 0.01 | air |  |
| 22 | 3.9976 | 0.34 | 1.497 / 81.54 | element 12 |
| 23 | -1.335 | 0.07 | 1.84661 / 23.78 | element 13 |
| 24 | -4.8819 | 0.07 | air |  |
| 25 | 3.1036 | 0.11 | 1.84661 / 23.78 | element 14 |
| 26 | 1.625 | 0.1 | air |  |
| 27 | 3.0287 | 0.63 | 1.62041 / 60.29 | element 15 |
| 28 | -1.2664 | 0.23 | 1.90366 / 31.32 | element 16 |
| 29 | -2.5836 | 0.3 | air |  |
| 30 | infinity | 0.14 | 1.51632 / 64 |  |
| 31 | infinity | 1.14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
