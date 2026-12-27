# Camera lens, 5 elements, 4.16 mm

- lens: US8982478B2/example-10
- source: US8982478B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.16 mm.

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
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.5626 | 0.706 | 1.54488 / 54.87 | element 1 |
| 3 | 25.3333 | 0.124 | air |  |
| 4 | -38 | 0.393 | 1.63351 / 23.63 | element 2 |
| 5 | 3.3009 | 0.258 | air |  |
| 6 | 7.7906 | 0.324 | 1.53391 / 55.89 | element 3 |
| 7 | -36.5464 | 0.475 | air |  |
| 8 | -2.7316 | 0.379 | 1.63351 / 23.63 | element 4 |
| 9 | -4.3519 | 0.124 | air |  |
| 10 | 1.1098 | 0.496 | 1.53391 / 55.89 | element 5 |
| 11 | 1.0504 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.676 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
