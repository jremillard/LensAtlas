# Camera lens, 8 elements, 8.155 mm

- lens: US12339424B2/table-1
- source: US12339424B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.155
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system and camera
module". It has 8 elements with spherical surfaces only. The focal length is 8.155 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.234 | 1.202 | 1.546 / 56 | element 1 |
| 2 | 26.65 | 0.04 | air |  |
| 3 | 9.269 | 0.285 | 1.644 / 23.5 | element 2 |
| 4 | 4.164 | 0.451 | air |  |
| 5 | 13.849 | 0.505 | 1.537 / 55.7 | element 3 |
| 6 | 94.75 | 0.331 | air |  |
| 7 | 418.688 | 0.564 | 1.644 / 23.5 | element 4 |
| 8 | 98.526 | 0.737 | air |  |
| 9 | -33.561 | 0.431 | 1.546 / 56 | element 5 |
| 10 | -26.31 | 0.385 | air |  |
| 11 | 14.163 | 0.452 | 1.57 / 37.4 | element 6 |
| 12 | 4.607 | 0.174 | air |  |
| 13 | 2.377 | 0.55 | 1.546 / 56 | element 7 |
| 14 | 21.284 | 0.604 | air |  |
| 15 | 39.157 | 0.52 | 1.537 / 55.7 | element 8 |
| 16 | 2.755 | 1.583 | air |  |
| 17 | 0.21 | 1.518 | air |  |
| 18 | 0.375 | -1.006742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1546 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.6229 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.003 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.1617 | mm | 0.241 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -200.2009 | mm | 1.6 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 218.5422 | mm | 1.75 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.1918 | mm | 0.0975 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.8525 | mm | 0.0388 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.5511 | mm | 0.0444 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.1833 | mm | 0.00873 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated -1.00674). The patent means something else, or the number was misread.
