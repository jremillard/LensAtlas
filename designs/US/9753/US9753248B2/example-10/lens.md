# Camera lens, 5 elements, 5.33 mm

- lens: US9753248B2/example-10
- source: US9753248B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 5.33 mm.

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
| 1 | 8.3435 | 1.15 | 1.5168 / 64.2 | element 1 |
| 2 | 3.0503 | 3.4495 | air |  |
| 3 | 8.9004 | 2.8257 | 1.755 / 52.3 | element 2 |
| 4 | -6.6069 | -0.1 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -2.3213 | 0.7501 | 1.61396 / 25.5 | element 3 |
| 7 | 5.2694 | 0.16 | air |  |
| 8 | 4.6143 | 1.7001 | 1.51104 / 56.8 | element 4 |
| 9 | -6.0013 | 0.27 | air |  |
| 10 | 3.2362 | 1.83 | 1.51104 / 56.8 | element 5 |
| 11 | -100 | 4 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.4048 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.33 | mm | 0.0213 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
