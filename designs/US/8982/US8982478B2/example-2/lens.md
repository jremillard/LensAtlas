# Camera lens, 5 elements, 4.19 mm

- lens: US8982478B2/example-2
- source: US8982478B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.19 mm.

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
| 2 | 1.5818 | 0.593 | 1.54488 / 54.87 | element 1 |
| 3 | -688.1717 | 0.139 | air |  |
| 4 | -11.1408 | 0.342 | 1.63351 / 23.63 | element 2 |
| 5 | 3.8441 | 0.281 | air |  |
| 6 | 3.7386 | 0.342 | 1.53391 / 55.89 | element 3 |
| 7 | 7.293 | 0.494 | air |  |
| 8 | -2.9484 | 0.395 | 1.63351 / 23.63 | element 4 |
| 9 | -4.7599 | 0.122 | air |  |
| 10 | 1.1342 | 0.52 | 1.53391 / 55.89 | element 5 |
| 11 | 1.0895 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.723 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.45 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
