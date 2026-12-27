# Camera lens, 7 elements, 4.3 mm

- lens: US11320632B2/embodiment-1
- source: US11320632B2
- example: Embodiment 1, TABLE-US-00014 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
mobile electronic device". It has 7 elements with spherical surfaces only. The focal length is 4.3
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8301 | 0.772 | 1.544 / 56.1 | element 1 |
| 2 | 6.2991 | 0.1447 | air |  |
| 3 | 8.2729 | 0.2 | 1.661 / 20.4 | element 2 |
| 4 | 3.5691 | 0.1696 | air |  |
| 5 | 3.7311 | 0.3337 | 1.544 / 56.1 | element 3 |
| 6 | 3.762 | 0.047 | air |  |
| 7 | 2.6622 | 0.23 | 1.544 / 56.1 | element 4 |
| 8 | 5.15 | 0.4686 | air |  |
| 9 | -1000 | 0.3109 | 1.661 / 20.4 | element 5 |
| 10 | -1000 | 0.197 | air |  |
| 11 | 1000 | 0.5668 | 1.639 / 23.5 | element 6 |
| 12 | -1000 | 0.1428 | air |  |
| 13 | 1.688 | 0.5353 | 1.534 / 55.7 | element 7 |
| 14 | 1.173 | 0.2666 | air |  |
| 15 | infinity | 0.11 | 1.518 / 64.2 |  |
| 16 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.66 | mm | 0.0773 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 173.727 | mm | 1.39 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.811 | mm | 0.0785 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12226873.6 | mm | 97800 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 782.559 | mm | 6.26 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.283 | mm | 0.0903 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
