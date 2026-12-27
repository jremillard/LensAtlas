# Camera lens, 6 elements, 1.06 mm

- lens: US9019634B2/example-7
- source: US9019634B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.06
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 1.06 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.3636 | 1.50044 | 1.883 / 40.8 | element 1 |
| 2 | 3.8317 | 2.61982 | air |  |
| 3 | -74.8232 | 1.00001 | 1.5339 / 55.9 | element 2 |
| 4 | 1.4606 | 2.04351 | air |  |
| 5 | -19.1195 | 1.70001 | 1.614 / 25.5 | element 3 |
| 6 | -4.1357 | 1.10024 | air |  |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 3.231 | 2.20145 | 1.6773 / 57.4 | element 4 |
| 9 | -3.5725 | 0.40387 | air |  |
| 10 | -2.5813 | 0.67076 | 1.9229 / 18.9 | element 5 |
| 11 | 12.7731 | 0.15007 | air |  |
| 12 | 3.0039 | 1.61783 | 1.5339 / 55.9 | element 6 |
| 13 | -2.8831 | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.49983 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
