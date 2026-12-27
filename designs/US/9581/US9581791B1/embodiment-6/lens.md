# Camera lens, 6 elements, 3.781 mm

- lens: US9581791B1/embodiment-6
- source: US9581791B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.781
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements with spherical surfaces only. The focal length is 3.781 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.71018026 | 2.091 | 1.833 / 42.77 | element 1 |
| 2 | 4.696281858 | 7.479 | air |  |
| 3 | 7.184392586 | 0.5 | 1.556 / 54.23 | element 2 |
| 4 | 4.073260152 | 0.778 | air |  |
| 5 | 7.459085455 | 4 | 1.847 / 23.8 | element 3 |
| 6 | 9.712976733 | 0.424 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 8.792717395 | 3.223 | 1.66 / 49.91 | element 4 |
| 9 | -6.169926191 | 0.1 | air |  |
| 10 | 11.64308311 | 2.652 | 1.605 / 53.87 | element 5 |
| 11 | -3.926490864 | 1.491 | 1.847 / 23.8 | element 6 |
| 12 | -146.0787985 | 0.102 | air |  |
| 13 | infinity | 1.5 | 1.517 / 64.13 |  |
| 14 | infinity | 5.387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.781 | mm | 0.0151 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.39 | mm | 0.0511 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.878 | mm | 0.143 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.728 | mm | 0.166 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.988 | mm | 0.0479 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.172 | mm | 0.0414 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.751 | mm | 0.038 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element3` (calculated 20.9228). The patent means something else, or the number was misread.
