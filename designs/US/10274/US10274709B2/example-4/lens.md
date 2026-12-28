# Camera lens, 14 elements, 122.217 mm, f/4.12

- lens: US10274709B2/example-4
- source: US10274709B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 122.217
- f_number: 4.12
- half_field_deg: 12.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 122.217 mm at f/4.12, with a half
field of 12.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.91333 | 4.8 | 1.48749 / 70.24 | element 1 |
| 2 | -901.23584 | 0.15 | air |  |
| 3 | 38.92064 | 7.162 | 1.497 / 81.54 | element 2 |
| 4 | -275.18451 | 1.31 | 1.60342 / 38.03 | element 3 |
| 5 | 31.57478 | 1.251 | air |  |
| 6 | 44.16878 | 3.935 | 1.6968 / 55.53 | element 4 |
| 7 | 265.97731 | 2.5 | air |  |
| 8 | -358.29452 | 1.3 | 1.762 / 40.1 | element 5 |
| 9 | 34.84547 | 2.888 | air |  |
| 10 | -169.11451 | 1.31 | 1.51742 / 52.43 | element 6 |
| 11 | 31.52882 | 3.921 | 1.84666 / 23.78 | element 7 |
| 12 | 158.13209 | 24.634 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 91.21953 | 6.01 | 1.59522 / 67.73 | element 8 |
| 15 | -37.66483 | 1.3 | 1.834 / 37.16 | element 9 |
| 16 | -83.57932 | 25.151 | air |  |
| 17 | -190.53218 | 2.84 | 1.834 / 37.16 | element 10 |
| 18 | -56.7881 | 1.5 | air |  |
| 19 | 178.57868 | 6.771 | 1.497 / 81.54 | element 11 |
| 20 | -38.36455 | 1.3 | 1.72342 / 37.95 | element 12 |
| 21 | -274.91269 | 15.49 | air |  |
| 22 | -67.59701 | 1.3 | 1.6134 / 44.27 | element 13 |
| 23 | 28.42693 | 6.51 | 1.61293 / 37 | element 14 |
| 24 | 213.66762 | 43.775 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.033 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 122.217 | mm | 0.489 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
