# Camera lens, 12 elements, 36.496 mm, f/1.587

- lens: US12687695B2/embodiment-6
- source: US12687695B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.496
- f_number: 1.587
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 12
elements with spherical surfaces only. The focal length is 36.496 mm at f/1.59.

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
| 1 | 32.602 | 7.228 | 1.6134 / 44.11 | element 1 |
| 2 | 939.232 | 5.109 | air |  |
| 3 | -178.532 | 3.675 | 1.5168 / 64.2 | element 2 |
| 4 | 18.134 | 9.755 | air |  |
| 5 | -21.446 | 1.096 | 1.7618 / 26.61 | element 3 |
| 6 | 151.343 | 2.014 | air |  |
| 7 | 204.42 | 5.604 | 1.881 / 40.16 | element 4 |
| 8 | -22.259 | 1.503 | air |  |
| 9 | -20.736 | 1.1 | 1.6034 / 38.01 | element 5 |
| 10 | 37.434 | 0 | air |  |
| 11 | 37.434 | 10.478 | 1.4586 / 90.19 | element 6 |
| 12 | -33.871 | 0.4 | air |  |
| 13 | 60.261 | 5 | 1.9229 / 20.88 | element 7 |
| 14 | -215.65 | 4.249 | air |  |
| 15 | -120.731 | 1 | 1.6034 / 38.01 | element 8 |
| 16 | 25.202 | 0 | air |  |
| 17 | 25.202 | 14.271 | 1.554 / 71.76 | element 9 |
| 18 | -43.08 | 1.5 | air |  |
| 19 | 29.723 | 8.368 | 1.5714 / 71.62 | element 10 |
| 20 | -74.717 | 0 | air |  |
| 21 | -74.717 | 3.525 | 1.7995 / 42.25 | element 11 |
| 22 | 18.848 | 1.773 | air |  |
| 23 | 20.117 | 16.802 | 1.5935 / 67 | element 12 |
| 24 | 1481.882 | 20.034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.496 | mm | 0.146 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 54.599 | mm | 0.437 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -31.534 | mm | 0.252 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.373 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.917 | mm | 0.183 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.821 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 40.549 | mm | 0.324 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 50.914 | mm | 0.407 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -34.25 | mm | 0.274 | printed | TABLE-US-00006 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 30.916 | mm | 0.247 | printed | TABLE-US-00006 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 38.203 | mm | 0.306 | printed | TABLE-US-00006 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -18.411 | mm | 0.147 | printed | TABLE-US-00006 or the text next to it |
| f_element12 | focal length of element 12 in air |  | 34.093 | mm | 0.273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful values** `f_element3` (calculated -24.5902), `f_element7` (calculated 51.4821): printed
  element focal length fits the e line (546 nm, the design's middle wavelength); the table's indices
  are d-line values.
- Field: the patent prints a full field image height of 4.0. The plots show that it is the height
  from the axis: it belongs to an angle of about 6.4 degrees.
