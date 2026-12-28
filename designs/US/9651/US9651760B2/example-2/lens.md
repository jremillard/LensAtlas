# Telephoto lens, 13 elements, 100 mm, f/1.91

- lens: US9651760B2/example-2
- source: US9651760B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.91
- half_field_deg: 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements with spherical surfaces only. The focal length is 100 mm at f/1.91, with a half
field of 5.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.0569 | 4.1037 | 1.48749 / 70.24 | element 1 |
| 2 | -824.4278 | 0.0556 | air |  |
| 3 | 69.3059 | 6.7493 | 1.48749 / 70.24 | element 2 |
| 4 | 412.4028 | 0.3933 | air |  |
| 5 | 66.2963 | 8.0791 | 1.497 / 81.54 | element 3 |
| 6 | -177.8554 | 2.7833 | 1.788 / 47.37 | element 4 |
| 7 | 100.552 | 1.2652 | air |  |
| 8 | 52.1313 | 3.2997 | 1.788 / 47.37 | element 5 |
| 9 | 32.5626 | 8.3394 | 1.497 / 81.54 | element 6 |
| 10 | 2249.8073 | 5.53 | air |  |
| 11 | -185.551 | 5.3523 | 1.92286 / 18.9 | element 7 |
| 12 | -116.8106 | 4.0497 | 1.48749 / 70.24 | element 8 |
| 13 | 30.8514 | 11.81 | air |  |
| 14 | infinity | 0.1501 | air | stop |
| 15 | 34.6128 | 2.2294 | 1.883 / 40.76 | element 9 |
| 16 | 25.4105 | 6.2478 | 1.59522 / 67.73 | element 10 |
| 17 | -83.0447 | 2.1126 | air |  |
| 18 | 82.5951 | 8.1978 | 1.84666 / 23.88 | element 11 |
| 19 | 131.9355 | 4.3777 | 1.744 / 44.79 | element 12 |
| 20 | 16.9566 | 8.3394 | air |  |
| 21 | 19.6778 | 7.8486 | 1.497 / 81.54 | element 13 |
| 22 | 37.4682 | 12.6535 | air |  |
| 23 | infinity | 1.1119 | 1.51633 / 64.14 |  |
| 24 | infinity | 3.3577 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
