# Camera lens, 14 elements, 116.362 mm, f/4.12

- lens: US10274709B2/example-1
- source: US10274709B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.362
- f_number: 4.12
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 116.362 mm at f/4.12, with a half
field of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.1548 | 4.75 | 1.48749 / 70.24 | element 1 |
| 2 | -227.30838 | 0.15 | air |  |
| 3 | 45.46342 | 6.55 | 1.497 / 81.54 | element 2 |
| 4 | -145.56 | 1.3 | 1.7495 / 35.28 | element 3 |
| 5 | 39.0618 | 0.6 | air |  |
| 6 | 47.51551 | 3.87 | 1.8515 / 40.78 | element 4 |
| 7 | 429.85501 | 3.231 | air |  |
| 8 | -204.55655 | 1.3 | 1.83481 / 42.72 | element 5 |
| 9 | 34.01646 | 4 | air |  |
| 10 | -67.3306 | 1.31 | 1.51742 / 52.43 | element 6 |
| 11 | 33.76 | 5.39 | 1.8 / 29.84 | element 7 |
| 12 | -133.90218 | 20.862 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 99.97122 | 6.45 | 1.497 / 81.54 | element 8 |
| 15 | -35.465 | 1.3 | 1.72 / 43.69 | element 9 |
| 16 | -70.4954 | 24.855 | air |  |
| 17 | -120.66013 | 2.74 | 1.70154 / 41.24 | element 10 |
| 18 | -50.75168 | 1.5 | air |  |
| 19 | 154.14868 | 4.98 | 1.497 / 81.54 | element 11 |
| 20 | -37.888 | 1.3 | 1.62588 / 35.7 | element 12 |
| 21 | -202.26127 | 26.884 | air |  |
| 22 | -51.37287 | 1.31 | 1.804 / 46.58 | element 13 |
| 23 | 39.448 | 5.38 | 1.834 / 37.16 | element 14 |
| 24 | infinity | 36.746 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.362 | mm | 0.465 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
