# Camera lens, 8 elements, 12.028 mm, f/1.8

- lens: US9638891B2/example-9
- source: US9638891B2
- example: Example 9, TABLE-US-00017 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.028
- f_number: 1.8
- half_field_deg: 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 12.028 mm at f/1.8, with a half field of
18.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.0081 | 2.226 | 1.51633 / 64.14 | element 1 |
| 2 | -38.26794 | 0.1 | air |  |
| 3 | 9.38414 | 2.407 | 1.48749 / 70.24 | element 2 |
| 4 | 6.04768 | 5.273 | air |  |
| 5 | -7.60796 | 1.627 | 1.52249 / 59.83 | element 3 |
| 6 | 15.17737 | 0.53 | air |  |
| 7 | infinity | 4.091 | 1.71299 / 53.87 | element 4 |
| 8 | -13.99347 | 1.598 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 56.21376 | 3.459 | 1.71299 / 53.87 | element 5 |
| 11 | -8.48644 | 3.958 | 1.8061 / 33.27 | element 6 |
| 12 | -14.38181 | 0.1 | air |  |
| 13 | 15.57228 | 2.704 | 1.80518 / 25.42 | element 7 |
| 14 | 8.06891 | 4.5 | 1.497 / 81.54 | element 8 |
| 15 | -78.75171 | 5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 7.122 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.028 | mm | 0.0481 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
