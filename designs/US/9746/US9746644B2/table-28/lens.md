# Camera lens, 7 elements, 4.533 mm

- lens: US9746644B2/table-28
- source: US9746644B2
- example: Table 28, TABLE-US-00028 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.533
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY., LTD. from the patent "Optical image capturing
system". It has 7 elements with spherical surfaces only. The focal length is 4.533 mm.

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
| 1 | 25.36451391 | 0.738 | 1.517 / 64.17 | element 1 |
| 2 | 3.814840722 | 4.177 | air |  |
| 3 | -5.869742397 | 4.088 | 2.001 / 29.13 | element 2 |
| 4 | -7.859911743 | 0.288 | air |  |
| 5 | infinity | -0.238 | air | stop |
| 6 | 7.089738144 | 0.628 | 2.001 / 29.13 | element 3 |
| 7 | -19.00560145 | 0.085 | air |  |
| 8 | -13.80805002 | 2.24 | 1.785 / 25.72 | element 4 |
| 9 | 6.184277598 | 0.191 | air |  |
| 10 | 9.170687832 | 2.757 | 1.497 / 81.61 | element 5 |
| 11 | -3.239441719 | 0.089 | air |  |
| 12 | -3.182834401 | 0.3 | 2.003 / 19.32 | element 6 |
| 13 | -4.929389706 | 5.084 | air |  |
| 14 | 9.455933568 | 2.116 | 1.702 / 41.15 | element 7 |
| 15 | 49.24152469 | 1.5 | air |  |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.685 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5332 | mm | 0.0181 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.766 | mm | 0.0701 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 747.408 | mm | 5.98 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.189 | mm | 0.0415 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.15 | mm | 0.0412 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.189 | mm | 0.0415 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.716 | mm | 0.0777 | printed | TABLE-US-00028 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 16.252 | mm | 0.13 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated 840.251), `f_element6` (calculated -9.79904). The patent means something
  else, or the number was misread.
