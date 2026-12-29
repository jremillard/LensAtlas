# Camera lens, 12 elements, 35.993 mm, f/1.425

- lens: US12687695B2/embodiment-2
- source: US12687695B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.993
- f_number: 1.425
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 35.993 mm at f/1.43.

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
| 1 | 34.6 | 4.11 | 1.804 / 46.57 | element 1 |
| 2 | -850 | 2.64 | air |  |
| 3 | -215 | 1.21 | 1.5891 / 61.25 | element 2 |
| 4 | 21.7 | 7.45 | air |  |
| 5 | -21.7 | 1.1 | 1.7847 / 25.72 | element 3 |
| 6 | 215 | 2.06 | air |  |
| 7 | 850 | 6.4 | 1.881 / 40.16 | element 4 |
| 8 | -24 | 3.16 | air |  |
| 9 | -22.683 | 2.7 | 1.6034 / 38.01 | element 5 |
| 10 | 50.66 | 0 | air |  |
| 11 | 50.66 | 10.31 | 1.4565 / 90.27 | element 6 |
| 12 | -37.87 | 0.4 | air |  |
| 13 | 72.36 | 8.27 | 1.9229 / 20.88 | element 7 |
| 14 | -72.36 | 2.11 | air |  |
| 15 | -50.66 | 2.04 | 1.6034 / 38.01 | element 8 |
| 16 | 33.41 | 0 | air |  |
| 17 | 33.41 | 15.52 | 1.554 / 71.76 | element 9 |
| 18 | -46.9 | 0.43 | air |  |
| 19 | 38 | 9.96 | 1.5714 / 71.62 | element 10 |
| 20 | -55 | 0 | air |  |
| 21 | -55 | 1.1 | 1.6989 / 30.05 | element 11 |
| 22 | 24 | 1.56 | air |  |
| 23 | 25.84 | 10.71 | 1.5941 / 60.47 | element 12 |
| 24 | 403.2 | 26.26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.993 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 41.227 | mm | 0.33 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.264 | mm | 0.266 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.839 | mm | 0.199 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.429 | mm | 0.211 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -25.45 | mm | 0.204 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 49.143 | mm | 0.393 | printed | TABLE-US-00002 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 39.868 | mm | 0.319 | printed | TABLE-US-00002 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -32.856 | mm | 0.263 | printed | TABLE-US-00002 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 37.707 | mm | 0.302 | printed | TABLE-US-00002 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 40.788 | mm | 0.326 | printed | TABLE-US-00002 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -23.583 | mm | 0.189 | printed | TABLE-US-00002 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 45.804 | mm | 0.366 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful values** `f_element3` (calculated -25.0674), `f_element7` (calculated 40.308): printed
  element focal length fits the e line (546 nm, the design's middle wavelength); the table's indices
  are d-line values.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
