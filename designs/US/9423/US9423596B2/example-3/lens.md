# Camera lens, 19 elements, 1 mm, f/1.9

- lens: US9423596B2/example-3
- source: US9423596B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Retrofocus-type wide angle lens and imaging
apparatus". It has 19 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with
a half field of 37.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.7506 | 0.31 | 1.7725 / 49.6 | element 1 |
| 2 | 10.2386 | 0.02 | air |  |
| 3 | 1.8527 | 0.07 | 1.618 / 63.33 | element 2 |
| 4 | 1.0431 | 0.54 | air |  |
| 5 | 6.0226 | 0.07 | 1.84661 / 23.78 | element 3 |
| 6 | 1.0148 | 0.36 | air |  |
| 7 | 7.6122 | 0.12 | 1.48749 / 70.23 | element 4 |
| 8 | 2.1337 | 0.67 | air |  |
| 9 | 7.9118 | 0.46 | 1.90366 / 31.32 | element 5 |
| 10 | -0.9529 | 0 | 1.56002 / 37.65 | element 6 |
| 11 | -0.9529 | 0.07 | 1.84661 / 23.78 | element 7 |
| 12 | -4.0727 | 0.16 | air |  |
| 13 | -2.1202 | 0.05 | 1.62041 / 60.29 | element 8 |
| 14 | 32.6064 | 0 | 1.56002 / 37.65 | element 9 |
| 15 | 32.6064 | 0.17 | 1.84661 / 23.78 | element 10 |
| 16 | -2.1682 | 0.43 | air |  |
| 17 | 1.249 | 0.12 | 1.51823 / 58.9 | element 11 |
| 18 | 1.8697 | 0.22 | air |  |
| 19 | infinity | 0.27 | air | stop |
| 20 | 2.4552 | 0.13 | 1.51742 / 52.43 | element 12 |
| 21 | 1.4662 | 0.25 | air |  |
| 22 | 2.7258 | 0.08 | 1.80518 / 25.42 | element 13 |
| 23 | 1.167 | 0 | 1.56002 / 37.65 | element 14 |
| 24 | 1.167 | 0.22 | 1.497 / 81.54 | element 15 |
| 25 | -4.7751 | 0.01 | air |  |
| 26 | 8.57 | 0.27 | 1.497 / 81.54 | element 16 |
| 27 | -0.9612 | 0 | 1.56002 / 37.65 | element 17 |
| 28 | -0.9612 | 0.07 | 1.84661 / 23.78 | element 18 |
| 29 | -3.0297 | 0.31 | air |  |
| 30 | 9.064 | 0.21 | 1.7495 / 35.28 | element 19 |
| 31 | -2.4861 | 1.02 | air |  |
| 32 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.48 | air | to the image |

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
