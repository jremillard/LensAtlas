# Zoom lens, 14 elements, 51.601 to 242.76 mm, f/4.3 to 6.47

- lens: US10310241B2/table-37
- source: US10310241B2
- example: Table 37, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.601 to 242.76
- f_number: 4.3 to 6.47
- half_field_deg: 16.3 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 14 elements
with spherical surfaces only. The focal length is 51.601 to 242.76 mm at f/4.3 to 6.47, with a half
field of 16.3 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 51.601 | 4.3 | 16.3 | 4.8 | 32.263 | 42.352111 |
| 2 | 100.118 | 5.25 | 8.2 | 36.184 | 19.735 | 58.423643 |
| 3 | 242.76 | 6.47 | 3.4 | 69.535 | 3.7 | 78.816594 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.372 | 4.737 | 1.64 / 60.08 | element 1 |
| 2 | 308.552 | 0.15 | air |  |
| 3 | 98.116 | 1.7 | 1.834 / 37.16 | element 2 |
| 4 | 45.864 | 6.874 | 1.48749 / 70.24 | element 3 |
| 5 | 320.457 | d5 | air |  |
| 6 | -543 | 1.2 | 1.6968 / 55.53 | element 4 |
| 7 | 20.527 | 4.2 | 1.84666 / 23.78 | element 5 |
| 8 | 50.126 | 2.806 | air |  |
| 9 | -56.691 | 1.5 | 1.83481 / 42.72 | element 6 |
| 10 | 113.676 | d10 | air |  |
| 11 | 66.417 | 3.581 | 1.7725 / 49.6 | element 7 |
| 12 | -89.59 | 2 | air |  |
| 13 | 26.536 | 5.796 | 1.497 / 81.55 | element 8 |
| 14 | -33.059 | 1.2 | 1.85026 / 32.27 | element 9 |
| 15 | 55.548 | 1.675 | air |  |
| 16 | infinity | 7.268 | air | stop |
| 17 | 125.175 | 2.873 | 1.62299 / 58.17 | element 10 |
| 18 | -26.979 | 1.2 | 1.6668 / 33.05 | element 11 |
| 19 | 61.108 | 5.654 | air |  |
| 20 | 97.439 | 3.45 | 1.80518 / 25.43 | element 12 |
| 21 | -37.663 | 16.06 | air |  |
| 22 | -22.183 | 1.5 | 1.91082 / 35.25 | element 13 |
| 23 | -96.715 | 0.2 | air |  |
| 24 | 58.834 | 2.633 | 1.6968 / 55.53 | element 14 |
| 25 | -310.598 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.601 | mm | 0.206 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.352 | mm | 0.169 | printed | TABLE-US-00037 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 16.3 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 100.118 | mm | 0.4 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.425 | mm | 0.234 | printed | TABLE-US-00037 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.2 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 242.76 | mm | 0.971 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.816 | mm | 0.315 | printed | TABLE-US-00037 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
