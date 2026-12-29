# Camera lens, 12 elements, 36.499 mm, f/1.622

- lens: US12687695B2/embodiment-3
- source: US12687695B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.499
- f_number: 1.622
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 36.499 mm at f/1.62.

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
| 1 | 31.233 | 9.611 | 1.804 / 46.57 | element 1 |
| 2 | -343.229 | 1.529 | air |  |
| 3 | -764.255 | 1.1 | 1.5891 / 61.25 | element 2 |
| 4 | 18.265 | 5.709 | air |  |
| 5 | -19.598 | 1.171 | 1.7847 / 25.72 | element 3 |
| 6 | 99.873 | 2.292 | air |  |
| 7 | 2562.896 | 4.898 | 1.881 / 40.16 | element 4 |
| 8 | -20.358 | 3.177 | air |  |
| 9 | -19.288 | 1.1 | 1.6034 / 38.01 | element 5 |
| 10 | 34.872 | 0 | air |  |
| 11 | 34.872 | 6.869 | 1.4565 / 90.27 | element 6 |
| 12 | -42.397 | 0.4 | air |  |
| 13 | 60.639 | 6.328 | 1.9229 / 20.88 | element 7 |
| 14 | -47.644 | 1.437 | air |  |
| 15 | -36.362 | 2.015 | 1.6034 / 38.01 | element 8 |
| 16 | 27.145 | 0 | air |  |
| 17 | 27.145 | 16 | 1.554 / 71.76 | element 9 |
| 18 | -36.672 | 0.4 | air |  |
| 19 | 32.12 | 7.47 | 1.5714 / 71.62 | element 10 |
| 20 | -46.37 | 0 | air |  |
| 21 | -46.37 | 1.709 | 1.6989 / 30.05 | element 11 |
| 22 | 22.101 | 7.064 | air |  |
| 23 | 27.549 | 15.162 | 1.5941 / 60.47 | element 12 |
| 24 | -154.509 | 19.606 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.499 | mm | 0.146 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 35.837 | mm | 0.287 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -30.146 | mm | 0.241 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.599 | mm | 0.165 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.811 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.298 | mm | 0.162 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 43.004 | mm | 0.344 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 29.419 | mm | 0.235 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -25.294 | mm | 0.202 | printed | TABLE-US-00003 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 30.826 | mm | 0.247 | printed | TABLE-US-00003 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 34.286 | mm | 0.274 | printed | TABLE-US-00003 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -21.03 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 40.458 | mm | 0.324 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful values** `f_element3` (calculated -20.7886), `f_element7` (calculated 29.7441): printed
  element focal length fits the e line (546 nm, the design's middle wavelength); the table's indices
  are d-line values.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
