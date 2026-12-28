# Zoom lens, 15 elements, 123.7 to 290.532 mm, f/4.6 to 6.03

- lens: US10310241B2/table-13
- source: US10310241B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 123.7 to 290.532
- f_number: 4.6 to 6.03
- half_field_deg: 6.5 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 15 elements
with spherical surfaces only. The focal length is 123.7 to 290.532 mm at f/4.6 to 6.03, with a half
field of 6.5 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 123.7 | 4.6 | 6.5 | 8.87 | 18.93 | 27.91 | 37.600536 |
| 2 | 199.066 | 5.1 | 4 | 51.24 | 7.36 | 13.25 | 59.675183 |
| 3 | 290.532 | 6.03 | 2.8 | 68.92 | 6.82 | 2.5 | 90.719435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.162 | 6.719 | 1.48749 / 70.24 | element 1 |
| 2 | 1062.964 | 0.15 | air |  |
| 3 | 72.242 | 1.7 | 1.79952 / 42.22 | element 2 |
| 4 | 40.808 | 7.95 | 1.497 / 81.55 | element 3 |
| 5 | 95.931 | d5 | air |  |
| 6 | -99.283 | 1.1 | 1.65412 / 39.68 | element 4 |
| 7 | 46.676 | 3.671 | 1.84666 / 23.78 | element 5 |
| 8 | -227.495 | 1.85 | air |  |
| 9 | -45.478 | 1.1 | 1.744 / 44.79 | element 6 |
| 10 | -130.368 | 4.24 | air |  |
| 11 | 1010.844 | 3.02 | 1.6968 / 55.53 | element 7 |
| 12 | -57.629 | 0.2 | air |  |
| 13 | 47.198 | 4.388 | 1.58913 / 61.13 | element 8 |
| 14 | -554.056 | 1.12 | 1.90366 / 31.31 | element 9 |
| 15 | 39.442 | d15 | air |  |
| 16 | infinity | 9.97 | air | stop |
| 17 | 1476.75 | 2.844 | 1.497 / 81.55 | element 10 |
| 18 | -113.772 | 1 | air |  |
| 19 | 2490.306 | 5.6 | 1.58913 / 61.13 | element 11 |
| 20 | -27.109 | 1 | 1.7495 / 35.33 | element 12 |
| 21 | -601.561 | 0.5 | air |  |
| 22 | 149.878 | 3.977 | 1.8044 / 39.58 | element 13 |
| 23 | -66.211 | d23 | air |  |
| 24 | -65.9 | 1.84 | 1.80518 / 25.43 | element 14 |
| 25 | -34.671 | 1.16 | air |  |
| 26 | -33.551 | 0.8 | 1.618 / 63.33 | element 15 |
| 27 | 52.978 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.7 | mm | 0.495 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.599 | mm | 0.15 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 6.5 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 199.066 | mm | 0.796 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.674 | mm | 0.239 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.0 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 290.532 | mm | 1.16 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 90.719 | mm | 0.363 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.8 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
