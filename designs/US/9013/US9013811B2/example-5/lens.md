# Camera lens, 4 elements, 7.339 mm

- lens: US9013811B2/example-5
- source: US9013811B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.339
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus using the
same". It has 4 elements with spherical surfaces only. The focal length is 7.339 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.573 | 2.2 | 1.48749 / 70.23 | element 1 |
| 2 | 2.7955 | 1.319 | air |  |
| 3 | infinity | 0.6 | air |  |
| 4 | 14.3411 | 4.644 | 1.755 / 52.32 | element 2 |
| 5 | -5.3834 | 0.7 | air |  |
| 6 | 9.2594 | 1.351 | 1.6336 / 23.59 | element 3 |
| 7 | 2.7555 | 0.62 | air |  |
| 8 | 5.9604 | 2.5 | 1.53391 / 55.96 | element 4 |
| 9 | -7.2648 | 6.5745 | air |  |
| 10 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.00005 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3388 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.9611 | mm | 0.0637 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.7686 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.7341 | mm | 0.0539 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.5643 | mm | 0.0525 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.4042 | mm | 0.0296 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
