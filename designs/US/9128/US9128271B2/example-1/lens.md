# Wide-angle lens, 17 elements, 1 mm, f/2.7

- lens: US9128271B2/example-1
- source: US9128271B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.7
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging
apparatus using it". It has 17 elements with spherical surfaces only. The focal length is 1 mm at
f/2.7, with a half field of 48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4609 | 0.45 | 1.83481 / 42.73 | element 1 |
| 2 | 6.3909 | 0.01 | air |  |
| 3 | 2.1006 | 0.09 | 1.834 / 37.16 | element 2 |
| 4 | 1.1634 | 0.38 | air |  |
| 5 | 2.0842 | 0.07 | 1.834 / 37.16 | element 3 |
| 6 | 1.024 | 0.47 | air |  |
| 7 | -19.5647 | 0.06 | 1.834 / 37.16 | element 4 |
| 8 | 1.2659 | 0.26 | air |  |
| 9 | 37.3869 | 0.26 | 1.69895 / 30.13 | element 5 |
| 10 | -2.6868 | 0.01 | air |  |
| 11 | 4.8307 | 0.78 | 1.48749 / 70.23 | element 6 |
| 12 | -0.9277 | 0.07 | 1.85026 / 32.27 | element 7 |
| 13 | -1.1884 | 0.06 | air |  |
| 14 | -2.0818 | 0.97 | 1.48749 / 70.23 | element 8 |
| 15 | -1.3653 | 0.16 | air |  |
| 16 | infinity | 0.24 | air | stop |
| 17 | -1.1638 | 0.06 | 1.54814 / 45.79 | element 9 |
| 18 | 2.1582 | 0.36 | 1.84661 / 23.78 | element 10 |
| 19 | -2.274 | 0.29 | air |  |
| 20 | -4.134 | 0.24 | 1.497 / 81.54 | element 11 |
| 21 | -1.0945 | 0.08 | 1.84661 / 23.78 | element 12 |
| 22 | -1.6544 | 0.05 | air |  |
| 23 | 3.4492 | 0.32 | 1.497 / 81.54 | element 13 |
| 24 | -1.5768 | 0.06 | 1.84661 / 23.78 | element 14 |
| 25 | -5.2658 | 0.15 | air |  |
| 26 | 2.8519 | 0.06 | 1.84661 / 23.78 | element 15 |
| 27 | 1.5215 | 0.17 | air |  |
| 28 | 3.3169 | 0.53 | 1.61272 / 58.72 | element 16 |
| 29 | -1.2464 | 0.16 | 1.90366 / 31.32 | element 17 |
| 30 | -2.482 | 0.3 | air |  |
| 31 | infinity | 0.14 | 1.51632 / 64 |  |
| 32 | infinity | 1.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
