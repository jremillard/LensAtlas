# Camera lens, 6 elements, 4.56 mm

- lens: US9453988B2/example-3
- source: US9453988B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.56 mm.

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
| 1 | 13.9661 | 0.80018 | 1.58913 / 61.1 | element 1 |
| 2 | 2.8193 | 2.56969 | air |  |
| 3 | 8.6404 | 3.00002 | 1.83481 / 42.7 | element 2 |
| 4 | -5.8697 | -0.1 | air |  |
| 5 | infinity | 1.26279 | air | stop |
| 6 | -5.441 | 0.7 | 1.6336 / 23.6 | element 3 |
| 7 | 4.0553 | 0.40002 | air |  |
| 8 | 5.0298 | 2.26274 | 1.53114 / 55.4 | element 4 |
| 9 | -6.1814 | 0.19103 | air |  |
| 10 | 4.1583 | 1.89836 | 1.53114 / 55.4 | element 5 |
| 11 | -36.0531 | 0.62096 | air |  |
| 12 | -13.0947 | 0.8 | 1.84666 / 23.8 | element 6 |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.55039 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
