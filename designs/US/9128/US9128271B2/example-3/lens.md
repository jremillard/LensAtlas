# Wide-angle lens, 17 elements, 1 mm, f/2.7

- lens: US9128271B2/example-3
- source: US9128271B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.7
- half_field_deg: 48.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging
apparatus using it". It has 17 elements with spherical surfaces only. The focal length is 1 mm at
f/2.7, with a half field of 48.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1991 | 0.47 | 1.83481 / 42.73 | element 1 |
| 2 | 5.649 | 0.01 | air |  |
| 3 | 1.9974 | 0.07 | 1.834 / 37.16 | element 2 |
| 4 | 1.106 | 0.36 | air |  |
| 5 | 1.8256 | 0.06 | 1.834 / 37.16 | element 3 |
| 6 | 0.9805 | 0.49 | air |  |
| 7 | -18.2893 | 0.06 | 1.834 / 37.16 | element 4 |
| 8 | 1.2781 | 0.24 | air |  |
| 9 | 23.3843 | 0.33 | 1.69895 / 30.13 | element 5 |
| 10 | -2.7244 | 0.02 | air |  |
| 11 | 6.3293 | 0.84 | 1.48749 / 70.23 | element 6 |
| 12 | -0.9022 | 0.06 | 1.85026 / 32.27 | element 7 |
| 13 | -1.1664 | 0.12 | air |  |
| 14 | -1.9751 | 0.68 | 1.48749 / 70.23 | element 8 |
| 15 | -1.3383 | 0.2 | air |  |
| 16 | infinity | 0.19 | air | stop |
| 17 | -1.1898 | 0.06 | 1.54814 / 45.79 | element 9 |
| 18 | 2.1447 | 0.5 | 1.84661 / 23.78 | element 10 |
| 19 | -2.3957 | 0.25 | air |  |
| 20 | -6.1556 | 0.24 | 1.43875 / 94.93 | element 11 |
| 21 | -1.1103 | 0.12 | 1.80518 / 25.42 | element 12 |
| 22 | -1.6359 | 0.01 | air |  |
| 23 | 3.3058 | 0.29 | 1.43875 / 94.93 | element 13 |
| 24 | -1.7665 | 0.07 | 1.84661 / 23.78 | element 14 |
| 25 | -5.4643 | 0.16 | air |  |
| 26 | 2.7418 | 0.06 | 1.84661 / 23.78 | element 15 |
| 27 | 1.5583 | 0.12 | air |  |
| 28 | 3.4126 | 0.69 | 1.618 / 63.33 | element 16 |
| 29 | -1.2509 | 0.13 | 1.90366 / 31.32 | element 17 |
| 30 | -2.5587 | 0.3 | air |  |
| 31 | infinity | 0.14 | 1.51632 / 64 |  |
| 32 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
