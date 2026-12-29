# Camera lens, 12 elements, 36.495 mm, f/1.445

- lens: US12687695B2/embodiment-4
- source: US12687695B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.495
- f_number: 1.445
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 36.495 mm at f/1.45.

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
| 1 | 31.757 | 4.163 | 1.804 / 46.57 | element 1 |
| 2 | -2207.146 | 1.742 | air |  |
| 3 | -924.555 | 1.1 | 1.5891 / 61.25 | element 2 |
| 4 | 20.975 | 7.148 | air |  |
| 5 | -23.199 | 1.1 | 1.7847 / 25.72 | element 3 |
| 6 | 192.113 | 2.06 | air |  |
| 7 | 524.129 | 8.188 | 1.881 / 40.16 | element 4 |
| 8 | -24.208 | 2.057 | air |  |
| 9 | -22.593 | 3.094 | 1.6034 / 38.01 | element 5 |
| 10 | 47.169 | 0 | air |  |
| 11 | 47.169 | 11.688 | 1.4565 / 90.27 | element 6 |
| 12 | -44.129 | 1.006 | air |  |
| 13 | 68.094 | 7.573 | 1.9229 / 20.88 | element 7 |
| 14 | -77.206 | 2.088 | air |  |
| 15 | -50.982 | 3.499 | 1.6034 / 38.01 | element 8 |
| 16 | 32.911 | 0 | air |  |
| 17 | 32.911 | 15.52 | 1.554 / 71.76 | element 9 |
| 18 | -47.028 | 0.4 | air |  |
| 19 | 38.153 | 8.933 | 1.5714 / 71.62 | element 10 |
| 20 | -55.367 | 0 | air |  |
| 21 | -55.367 | 1.177 | 1.6989 / 30.05 | element 11 |
| 22 | 22.217 | 1.348 | air |  |
| 23 | 23.421 | 17.447 | 1.5941 / 60.47 | element 12 |
| 24 | 160.673 | 21.107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.495 | mm | 0.146 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.772 | mm | 0.31 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.663 | mm | 0.277 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.08 | mm | 0.209 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.294 | mm | 0.21 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -24.744 | mm | 0.198 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 51.897 | mm | 0.415 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 39.771 | mm | 0.318 | printed | TABLE-US-00004 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -32.428 | mm | 0.259 | printed | TABLE-US-00004 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 37.431 | mm | 0.299 | printed | TABLE-US-00004 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 40.817 | mm | 0.327 | printed | TABLE-US-00004 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -22.366 | mm | 0.179 | printed | TABLE-US-00004 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 43.885 | mm | 0.351 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful values** `f_element3` (calculated -26.3196), `f_element7` (calculated 40.2107): printed
  element focal length fits the e line (546 nm, the design's middle wavelength); the table's indices
  are d-line values.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
