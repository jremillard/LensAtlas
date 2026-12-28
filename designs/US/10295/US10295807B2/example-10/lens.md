# Zoom lens, 16 elements, 12.705 to 732.437 mm, f/3.92 to 7.8

- lens: US10295807B2/example-10
- source: US10295807B2
- example: Example 10, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.705 to 732.437
- f_number: 3.92 to 7.8
- half_field_deg: 20 to 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements with spherical surfaces only. The focal length is 12.705 to 732.437 mm at f/3.92 to 7.8,
with a half field of 20 to 0.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 12.705 | 3.92 | 20 | 5.497 | 192.124 | 3.497 |
| 2 | 80.231 | 4.94 | 3.3 | 106.159 | 80.129 | 14.83 |
| 3 | 732.437 | 7.8 | 0.4 | 147.464 | 6.472 | 47.182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.70404 | 2.52 | 1.5168 / 64.2 | element 1 |
| 2 | 96.4083 | 17.892 | 1.497 / 81.54 | element 2 |
| 3 | -363.13872 | 0.117 | air |  |
| 4 | 128.03255 | 12.263 | 1.497 / 81.54 | element 3 |
| 5 | -1482.97512 | 4.084 | air |  |
| 6 | -742.62325 | 4 | 1.762 / 40.1 | element 4 |
| 7 | 253.89024 | d7 | air |  |
| 8 | 73.32512 | 5 | 1.95375 / 32.32 | element 5 |
| 9 | 19.79985 | 8.02 | 1.90366 / 31.31 | element 6 |
| 10 | 31.04454 | 5.129 | air |  |
| 11 | -44.0018 | 1.02 | 1.881 / 40.14 | element 7 |
| 12 | 20.00014 | 5.207 | 1.92286 / 20.88 | element 8 |
| 13 | 121.71146 | d13 | air |  |
| 14 | -309.58271 | 2.422 | 1.497 / 81.54 | element 9 |
| 15 | -54.76137 | 2.444 | air |  |
| 16 | 366.48003 | 2.259 | 1.497 / 81.54 | element 10 |
| 17 | -92.63774 | 3.057 | air |  |
| 18 | 47.74722 | 1.5 | 1.62588 / 35.7 | element 11 |
| 19 | 18.11373 | 4.728 | 1.618 / 63.33 | element 12 |
| 20 | 514.97999 | d20 | air |  |
| 21 | infinity | 3.725 | air | stop |
| 22 | -51.82775 | 1.385 | 1.883 / 40.8 | element 13 |
| 23 | 77.9968 | 3.857 | air |  |
| 24 | 20.13447 | 6 | 1.6398 / 34.47 | element 14 |
| 25 | 41.31384 | 17.958 | air |  |
| 26 | 118.21005 | 0.9 | 1.8515 / 40.78 | element 15 |
| 27 | 10.34443 | 5.01 | 1.59551 / 39.24 | element 16 |
| 28 | -39.13153 | 20 | air |  |
| 29 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 30 | infinity | 9.032 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.705 | mm | 0.0508 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 80.231 | mm | 0.321 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 732.437 | mm | 2.93 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
