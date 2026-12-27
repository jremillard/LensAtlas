# Camera lens, 5 elements, 4.34 mm

- lens: US8670192B2/example-22
- source: US8670192B2
- example: Example 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.34 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.5449 | 1.1959 | 1.54036 / 63.1 | element 1 |
| 2 | 2.6658 | 2.1 | air |  |
| 3 | infinity | -0.4143 | air | stop |
| 4 | 4.9308 | 3.4845 | 1.85692 / 41.4 | element 2 |
| 5 | -6.1681 | 0.6837 | air |  |
| 6 | -6.4281 | 0.7 | 1.68522 / 18.5 | element 3 |
| 7 | 8.3818 | 0.15 | air |  |
| 8 | 13.6254 | 1.3016 | 1.59779 / 61.1 | element 4 |
| 9 | -10.258 | 0.2 | air |  |
| 10 | 6.0196 | 1.6 | 1.52097 / 63.9 | element 5 |
| 11 | -17.0152 | 4 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.1345 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
