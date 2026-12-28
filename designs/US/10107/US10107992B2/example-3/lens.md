# Telephoto lens, 17 elements, 291.04 mm, f/4.08

- lens: US10107992B2/example-3
- source: US10107992B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 291.04
- f_number: 4.08
- half_field_deg: 2.13
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 17 elements with spherical surfaces only. The focal length is 291.04 mm at
f/4.08, with a half field of 2.13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.135 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.614 | 10.6 | 1.48749 / 70.23 | element 1 |
| 2 | 354.62 | 44.96 | air |  |
| 3 | 121.115 | 3.2 | 1.734 / 51.47 | element 2 |
| 4 | 51.291 | 9.2 | 1.43875 / 94.93 | element 3 |
| 5 | 492.362 | 1 | air |  |
| 6 | 63.414 | 10.48 | 1.43875 / 94.93 | element 4 |
| 7 | -127.021 | 3.06 | 1.8061 / 40.92 | element 5 |
| 8 | 204.246 | 23.99 | air |  |
| 9 | 73.423 | 2.67 | 1.734 / 51.47 | element 6 |
| 10 | 38.139 | 7.38 | 1.54814 / 45.79 | element 7 |
| 11 | -653.693 | 4.07 | air |  |
| 12 | infinity | 20.35 | air | stop |
| 13 | 684.319 | 2.1 | 1.8081 / 22.76 | element 8 |
| 14 | -99.61 | 0.8 | 1.713 / 53.87 | element 9 |
| 15 | 30.683 | 24.09 | air |  |
| 16 | 35.344 | 5.38 | 1.43875 / 94.93 | element 10 |
| 17 | -90.808 | 3.94 | air |  |
| 18 | 181.821 | 2.45 | 1.92286 / 18.9 | element 11 |
| 19 | -68.416 | 0.9 | 1.618 / 63.4 | element 12 |
| 20 | 21.925 | 4.19 | air |  |
| 21 | -34.422 | 0.9 | 1.713 / 53.87 | element 13 |
| 22 | 54.789 | 3.11 | air |  |
| 23 | 57.947 | 7.94 | 1.74951 / 35.33 | element 14 |
| 24 | -24.316 | 1.8 | 1.92286 / 20.88 | element 15 |
| 25 | -82.795 | 0.2 | air |  |
| 26 | 60 | 8.58 | 1.65412 / 39.68 | element 16 |
| 27 | -26.918 | 2.3 | 1.92286 / 20.88 | element 17 |
| 28 | -50.468 | 30.12 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 291.04 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.135 deg | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
