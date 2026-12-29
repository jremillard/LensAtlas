# Camera lens, 12 elements, 36.004 mm, f/1.454

- lens: US12687695B2/embodiment-1
- source: US12687695B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.004
- f_number: 1.454
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 36.004 mm at f/1.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.2 | 3.44 | 1.7725 / 49.6 | element 1 |
| 2 | 342.44 | 3.28 | air |  |
| 3 | -183.06 | 1.1 | 1.5163 / 64.14 | element 2 |
| 4 | 22.28 | 11.6 | air |  |
| 5 | -22.28 | 3.5 | 1.6201 / 36.43 | element 3 |
| 6 | 45.76 | 0 | air |  |
| 7 | 45.76 | 11.2 | 1.5928 / 68.62 | element 4 |
| 8 | -32.96 | 0.5 | air |  |
| 9 | -41.59 | 2.27 | 1.6134 / 44.27 | element 5 |
| 10 | 67.87 | 0 | air |  |
| 11 | 67.87 | 10.17 | 1.5928 / 68.62 | element 6 |
| 12 | -46.88 | 1.16 | air |  |
| 13 | 69.89 | 7.4 | 1.8052 / 25.46 | element 7 |
| 14 | -180.76 | 1.74 | air |  |
| 15 | 70.94 | 3.5 | 1.6134 / 44.27 | element 8 |
| 16 | 34.12 | 0 | air |  |
| 17 | 34.12 | 9.69 | 1.497 / 81.61 | element 9 |
| 18 | -494.72 | 0.35 | air |  |
| 19 | 39.2 | 12 | 1.5928 / 68.62 | element 10 |
| 20 | -39.2 | 0 | air |  |
| 21 | -39.2 | 1.4 | 1.6201 / 36.43 | element 11 |
| 22 | 17.51 | 1.5 | air |  |
| 23 | 18.14 | 7.1 | 1.4388 / 94.95 | element 12 |
| 24 | 125.49 | 26.759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.004 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 56.748 | mm | 0.454 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -38.256 | mm | 0.306 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.544 | mm | 0.188 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 34.012 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -41.487 | mm | 0.332 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 48.203 | mm | 0.386 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 62.854 | mm | 0.503 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -110.607 | mm | 0.885 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 64.428 | mm | 0.515 | printed | TABLE-US-00001 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 34.942 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -19.212 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 47.255 | mm | 0.378 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `f_element7` (calculated 63.4312): printed element focal length fits the e line
  (546 nm, the design's middle wavelength); the table's indices are d-line values.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
