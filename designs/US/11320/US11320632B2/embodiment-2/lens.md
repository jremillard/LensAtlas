# Camera lens, 7 elements, 4.31 mm

- lens: US11320632B2/embodiment-2
- source: US11320632B2
- example: Embodiment 2, TABLE-US-00016 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.31
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
mobile electronic device". It has 7 elements with spherical surfaces only. The focal length is 4.31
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
| 1 | 1.8308 | 0.7752 | 1.544 / 56.1 | element 1 |
| 2 | 6.2824 | 0.0847 | air |  |
| 3 | 6.861 | 0.2 | 1.661 / 20.4 | element 2 |
| 4 | 3.258 | 0.1828 | air |  |
| 5 | 3.2915 | 0.3477 | 1.544 / 56.1 | element 3 |
| 6 | 3.5544 | 0.0538 | air |  |
| 7 | 2.8234 | 0.23 | 1.544 / 56.1 | element 4 |
| 8 | 5.1757 | 0.4972 | air |  |
| 9 | -1000 | 0.3274 | 1.65 / 21.5 | element 5 |
| 10 | -1000 | 0.166 | air |  |
| 11 | 1000 | 0.58 | 1.614 / 26 | element 6 |
| 12 | -1000 | 0.1257 | air |  |
| 13 | 1.821 | 0.575 | 1.537 / 55.7 | element 7 |
| 14 | 1.2228 | 0.2594 | air |  |
| 15 | infinity | 0.11 | 1.518 / 64.2 |  |
| 16 | infinity | 0.6413 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.31 | mm | 0.0172 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.475 | mm | 0.0358 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.598 | mm | 0.0768 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 55.807 | mm | 0.446 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.039 | mm | 0.0883 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11926835.3 | mm | 95400 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 814.422 | mm | 6.52 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
