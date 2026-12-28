# Zoom lens, 14 elements, 51.4 to 194.569 mm, f/4.2 to 5.78

- lens: US10310241B2/table-41
- source: US10310241B2
- example: Table 41, TABLE-US-00041 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.4 to 194.569
- f_number: 4.2 to 5.78
- half_field_deg: 16.4 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 51.4 to 194.569 mm at f/4.2 to 5.78, with a half
field of 16.4 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 51.4 | 4.2 | 16.4 | 4.123 | 30.639 | 41.255262 |
| 2 | 99.844 | 5.22 | 8.2 | 35.391 | 15.174 | 59.437551 |
| 3 | 194.569 | 5.78 | 4.2 | 74.884 | 3.057 | 69.546667 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.592 | 5.865 | 1.603 / 65.44 | element 1 |
| 2 | 7024.156 | 1.966 | air |  |
| 3 | 312.454 | 1.7 | 1.788 / 47.37 | element 2 |
| 4 | 41.001 | 7.378 | 1.603 / 65.44 | element 3 |
| 5 | 425.713 | d5 | air |  |
| 6 | -103.502 | 1.2 | 1.6779 / 55.34 | element 4 |
| 7 | 24.583 | 4.2 | 1.84666 / 23.78 | element 5 |
| 8 | 74.776 | 2.806 | air |  |
| 9 | -90.36 | 1.5 | 1.834 / 37.16 | element 6 |
| 10 | 114.204 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 274.288 | 4.056 | 1.734 / 51.47 | element 7 |
| 13 | -103.948 | 0.1 | air |  |
| 14 | 25.754 | 6.106 | 1.497 / 81.55 | element 8 |
| 15 | -52.422 | 1.2 | 1.85026 / 32.27 | element 9 |
| 16 | 109.204 | 15 | air |  |
| 17 | 16.828 | 3.6 | 1.618 / 63.33 | element 10 |
| 18 | 25.738 | 1.2 | 1.58313 / 59.37 | element 11 |
| 19 | 17.186 | 7.296 | air |  |
| 20 | 33.718 | 3.45 | 1.6968 / 55.53 | element 12 |
| 21 | -49.965 | 4.207 | air |  |
| 22 | -18.238 | 1.5 | 1.883 / 40.76 | element 13 |
| 23 | 108.501 | 0.2 | air |  |
| 24 | 54.25 | 2.633 | 1.74 / 28.3 | element 14 |
| 25 | -118.278 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.4 | mm | 0.206 | printed | TABLE-US-00041 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.257 | mm | 0.165 | printed | TABLE-US-00041 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.4 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00041 or the text next to it |
| f_2 | focal length | position 2 | 99.844 | mm | 0.399 | printed | TABLE-US-00041 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.441 | mm | 0.238 | printed | TABLE-US-00041 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.2 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00041 or the text next to it |
| f_3 | focal length | position 3 | 194.569 | mm | 0.778 | printed | TABLE-US-00041 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.548 | mm | 0.278 | printed | TABLE-US-00041 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00041 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
