# Camera lens, 6 elements, 4.22 mm

- lens: US9176305B2/example-3
- source: US9176305B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.22 mm.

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
| 1 | 20.0129 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2427 | 1.5 | air |  |
| 3 | 13.4957 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -10.1818 | 0.3534 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -15.9152 | 0.8 | 1.61396 / 25.5 | element 3 |
| 7 | 4.2073 | 0.5 | air |  |
| 8 | infinity | 2.9 | 1.755 / 52.3 | element 4 |
| 9 | -5.3446 | 0.15 | air |  |
| 10 | 4.4186 | 2.85 | 1.53389 / 56 | element 5 |
| 11 | -5.3999 | 1 | air |  |
| 12 | -5.755 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -69.4406 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3017 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.91 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.08 | mm | 0.0566 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
