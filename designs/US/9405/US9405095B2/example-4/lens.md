# Camera lens, 9 elements, 100 mm, f/1.9

- lens: US9405095B2/example-4
- source: US9405095B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.50514 | 8.543 | 1.8061 / 33.27 | element 1 |
| 2 | 612.45693 | 7.471 | air |  |
| 3 | 53.44536 | 10.255 | 1.834 / 37.16 | element 2 |
| 4 | 71.74002 | 1.51 | air |  |
| 5 | 114.64171 | 8.593 | 1.53715 / 74.81 | element 3 |
| 6 | -487.45056 | 3.333 | 1.84666 / 23.78 | element 4 |
| 7 | 30.52797 | 18.693 | air |  |
| 8 | infinity | 10.168 | air | stop |
| 9 | -27.39761 | 1.613 | 1.51742 / 52.43 | element 5 |
| 10 | 158.78094 | 12.547 | 1.618 / 63.33 | element 6 |
| 11 | -39.10354 | 0.133 | air |  |
| 12 | 548.33896 | 5.111 | 1.71299 / 53.87 | element 7 |
| 13 | -74.49228 | 15.19 | air |  |
| 14 | 124.10376 | 11.75 | 1.497 / 81.54 | element 8 |
| 15 | -106.99366 | 4 | 1.54814 / 45.79 | element 9 |
| 16 | -2419.83302 | 40.818 | air |  |
| 17 | infinity | 1.333 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.267 | air |  |
| 19 | infinity | 1.733 | 1.5168 / 64.2 |  |
| 20 | infinity | 7.789 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
