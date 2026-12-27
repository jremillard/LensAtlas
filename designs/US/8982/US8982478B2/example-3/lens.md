# Camera lens, 5 elements, 4.21 mm

- lens: US8982478B2/example-3
- source: US8982478B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.6188 | 0.725 | 1.54488 / 54.87 | element 1 |
| 3 | 76.0068 | 0.117 | air |  |
| 4 | -12.2095 | 0.322 | 1.63351 / 23.63 | element 2 |
| 5 | 4.1487 | 0.29 | air |  |
| 6 | 2.9313 | 0.311 | 1.53391 / 55.89 | element 3 |
| 7 | 4.3759 | 0.513 | air |  |
| 8 | -3.0842 | 0.365 | 1.61399 / 25.48 | element 4 |
| 9 | -4.2231 | 0.129 | air |  |
| 10 | 1.1536 | 0.487 | 1.53391 / 55.89 | element 5 |
| 11 | 1.0541 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.686 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.42 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
