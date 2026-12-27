# Camera lens, 6 elements, 4.99 mm

- lens: US9176305B2/example-15
- source: US9176305B2
- example: Example 15, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.99 mm.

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
| 1 | -26.1336 | 1.7501 | 1.58913 / 61.1 | element 1 |
| 2 | 3.7248 | 1.2501 | air |  |
| 3 | 6.2751 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -8.5107 | 0.2573 | air |  |
| 5 | infinity | 0.7014 | air | stop |
| 6 | -4.3476 | 0.8 | 1.61396 / 25.5 | element 3 |
| 7 | 9.5982 | 0.6418 | air |  |
| 8 | 18.4918 | 2.95 | 1.62041 / 60.3 | element 4 |
| 9 | -4.6259 | 0.15 | air |  |
| 10 | 6.8235 | 2.8501 | 1.53389 / 56 | element 5 |
| 11 | -10.5477 | 1 | air |  |
| 12 | -7.7189 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.44 | mm | 0.0355 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.27 | mm | 0.0502 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.23 | mm | 0.0658 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.86 | mm | 0.0869 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
