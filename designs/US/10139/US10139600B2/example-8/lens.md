# Camera lens, 14 elements, 112.79 mm, f/2.12

- lens: US10139600B2/example-8
- source: US10139600B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 112.79
- f_number: 2.12
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 112.79 mm at f/2.12, with a half field
of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.843 | 3.7404 | 1.95375 / 32.32 | element 1 |
| 2 | 265.6927 | 0.1 | air |  |
| 3 | 86.0594 | 5.9804 | 1.59282 / 68.62 | element 2 |
| 4 | -802.598 | 0.4828 | air |  |
| 5 | infinity | 1.8504 | 1.51742 / 52.43 | element 3 |
| 6 | 67.2071 | 4.5996 | 1.883 / 39.22 | element 4 |
| 7 | 189.9282 | 1.5273 | air |  |
| 8 | infinity | 1.7714 | 1.6398 / 34.49 | element 5 |
| 9 | 32.7704 | 10.0753 | 1.55032 / 75.5 | element 6 |
| 10 | infinity | 8.1423 | air |  |
| 11 | infinity | 4.9558 | air | stop |
| 12 | -304.0663 | 2.6215 | 2.1042 / 17.02 | element 7 |
| 13 | -88.3528 | 1.2286 | 1.883 / 39.22 | element 8 |
| 14 | 51.3848 | 17.9121 | air |  |
| 15 | -270.58 | 4.4432 | 1.55032 / 75.5 | element 9 |
| 16 | -47.6213 | 1.6334 | 1.68893 / 31.16 | element 10 |
| 17 | -103.0283 | 0.1 | air |  |
| 18 | 51.446 | 8.7496 | 1.59282 / 68.62 | element 11 |
| 19 | -76.6667 | 1.8404 | 1.76182 / 26.61 | element 12 |
| 20 | 76.6667 | 12.3269 | air |  |
| 21 | 121.5127 | 6.9511 | 2.001 / 29.13 | element 13 |
| 22 | -94.5159 | 20.4244 | air |  |
| 23 | -42.7014 | 1.5636 | 1.5168 / 64.2 | element 14 |
| 24 | -236.9069 | 21.9965 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 112.79 | mm | 0.451 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 25.12 | mm | 0.1 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
