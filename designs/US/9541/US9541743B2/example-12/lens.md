# Camera lens, 13 elements, 10 mm, f/2.3

- lens: US9541743B2/example-12
- source: US9541743B2
- example: Example 12, TABLE-US-00025 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.3
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 13 elements with spherical surfaces only. The focal length is 10 mm at
f/2.3, with a half field of 18.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.1839 | 2.134 | 1.72342 / 37.95 | element 1 |
| 2 | -103.2523 | 1.602 | air |  |
| 3 | 39.3346 | 1.146 | 1.7432 / 49.34 | element 2 |
| 4 | 11.4922 | 1.994 | air |  |
| 5 | -17.9482 | 0.562 | 1.80518 / 25.42 | element 3 |
| 6 | 18.8292 | 8.295 | air |  |
| 7 | -135.151 | 1.748 | 1.80518 / 25.42 | element 4 |
| 8 | -22.8628 | 13.972 | air |  |
| 9 | 33.8765 | 1.146 | 1.63854 / 55.38 | element 5 |
| 10 | -73.284 | 7.509 | air |  |
| 11 | infinity | 9.716 | air | stop |
| 12 | 1050.3377 | 2.191 | 1.58913 / 61.14 | element 6 |
| 13 | -10.9223 | 0.859 | 1.834 / 37.16 | element 7 |
| 14 | -16.965 | 0.572 | air |  |
| 15 | 18.8345 | 0.652 | 1.48749 / 70.23 | element 8 |
| 16 | 18.9037 | 0.405 | 1.58144 / 40.75 | element 9 |
| 17 | 10.2656 | 1.735 | air |  |
| 18 | -8.1473 | 0.862 | 1.804 / 46.58 | element 10 |
| 19 | 17.1499 | 3.023 | 1.497 / 81.54 | element 11 |
| 20 | -13.3324 | 0 | air |  |
| 21 | 46.1892 | 2.546 | 1.497 / 81.54 | element 12 |
| 22 | -10.8541 | 0.344 | air |  |
| 23 | 16.467 | 2.906 | 1.497 / 81.54 | element 13 |
| 24 | -1073.5805 | 5.17 | air |  |
| 25 | infinity | 20.047 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.859 | 1.50847 / 61.19 |  |
| 27 | infinity | 0.002286 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
