# Camera lens, 12 elements, 36.493 mm, f/1.521

- lens: US12687695B2/embodiment-5
- source: US12687695B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.493
- f_number: 1.521
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 36.493 mm at f/1.52.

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
| 1 | 37.836 | 4.214 | 1.804 / 46.57 | element 1 |
| 2 | -1106.053 | 3.407 | air |  |
| 3 | -206.835 | 2.956 | 1.5891 / 61.25 | element 2 |
| 4 | 21.269 | 6.412 | air |  |
| 5 | -20.976 | 1.612 | 1.7847 / 25.72 | element 3 |
| 6 | 231.79 | 2.075 | air |  |
| 7 | 3160.842 | 5.322 | 1.881 / 40.16 | element 4 |
| 8 | -24.257 | 5.218 | air |  |
| 9 | -23.186 | 1.624 | 1.6034 / 38.01 | element 5 |
| 10 | 54.244 | 0 | air |  |
| 11 | 54.244 | 9.206 | 1.4565 / 90.27 | element 6 |
| 12 | -35.073 | 0.4 | air |  |
| 13 | 72.437 | 7.058 | 1.9229 / 20.88 | element 7 |
| 14 | -71.17 | 2.366 | air |  |
| 15 | -50.389 | 4.5 | 1.6034 / 38.01 | element 8 |
| 16 | 32.574 | 0 | air |  |
| 17 | 32.574 | 13.09 | 1.554 / 71.76 | element 9 |
| 18 | -46.293 | 1.501 | air |  |
| 19 | 35.245 | 8.803 | 1.5714 / 71.62 | element 10 |
| 20 | -57.172 | 0 | air |  |
| 21 | -57.172 | 1.1 | 1.6989 / 30.05 | element 11 |
| 22 | 25.803 | 5.263 | air |  |
| 23 | 30.838 | 5.861 | 1.5941 / 60.47 | element 12 |
| 24 | -425.564 | 29.772 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.493 | mm | 0.146 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 45.346 | mm | 0.363 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.452 | mm | 0.26 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.221 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.184 | mm | 0.217 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -26.542 | mm | 0.212 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 48.094 | mm | 0.385 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 39.402 | mm | 0.315 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -31.93 | mm | 0.255 | printed | TABLE-US-00005 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 36.569 | mm | 0.293 | printed | TABLE-US-00005 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 39.396 | mm | 0.315 | printed | TABLE-US-00005 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -25.1 | mm | 0.201 | printed | TABLE-US-00005 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 48.442 | mm | 0.388 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful values** `f_element3` (calculated -24.4444), `f_element7` (calculated 39.8377): printed
  element focal length fits the e line (546 nm, the design's middle wavelength); the table's indices
  are d-line values.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
