# Camera lens, 5 elements, 4.15 mm

- lens: US8982478B2/example-11
- source: US8982478B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 5 elements with spherical surfaces only. The focal length is 4.15 mm.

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
| 2 | 1.635 | 0.737 | 1.54488 / 54.87 | element 1 |
| 3 | 25.3333 | 0.103 | air |  |
| 4 | 10.7316 | 0.375 | 1.63351 / 23.63 | element 2 |
| 5 | 2.5832 | 0.258 | air |  |
| 6 | 8.9577 | 0.374 | 1.53391 / 55.89 | element 3 |
| 7 | -37.9403 | 0.492 | air |  |
| 8 | -2.8162 | 0.366 | 1.63351 / 23.63 | element 4 |
| 9 | -4.223 | 0.154 | air |  |
| 10 | 1.1126 | 0.49 | 1.53391 / 55.89 | element 5 |
| 11 | 1.0205 | 0.543 | air |  |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.614 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.33 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
