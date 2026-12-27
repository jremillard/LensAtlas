# Camera lens, 6 elements, 4.303 mm

- lens: US12663614B2/example-1
- source: US12663614B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.303
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements with spherical surfaces only. The focal length is 4.303 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.2396 | 0.3753 | 1.546 / 56.241 | element 1 |
| 2 | -4.4483 | 0.05 | air |  |
| 3 | 2.2768 | 0.3054 | 1.619 / 25.9402 | element 2 |
| 4 | 1.9091 | 0.3104 | air |  |
| 5 | infinity | 0.2049 | air | stop |
| 6 | 11.4563 | 0.6556 | 1.546 / 56.241 | element 3 |
| 7 | -3.2842 | 0.3742 | air |  |
| 8 | -2.603 | 0.45 | 1.6773 / 19.2373 | element 4 |
| 9 | -6.8792 | 0.5317 | air |  |
| 10 | 132.9675 | 0.8344 | 1.546 / 56.241 | element 5 |
| 11 | -2.2669 | 0.7245 | air |  |
| 12 | 2.0456 | 0.64 | 1.5369 / 55.6518 | element 6 |
| 13 | 1.0556 | 0.6276 | air |  |
| 14 | infinity | 0.21 | 1.5183 / 64.1973 |  |
| 15 | infinity | 0.6362 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3025 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.0834 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.9775 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.7498 | mm | 0.038 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.457 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.091 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.247 | mm | 0.042 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
