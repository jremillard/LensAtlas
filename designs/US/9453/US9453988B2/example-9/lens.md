# Camera lens, 6 elements, 4.75 mm

- lens: US9453988B2/example-9
- source: US9453988B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.75 mm.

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
| 1 | 21.0002 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.313 | 2.55374 | air |  |
| 3 | 10.6418 | 4.16 | 1.83481 / 42.7 | element 2 |
| 4 | -6.5668 | 0.2 | air |  |
| 5 | infinity | 0.81929 | air | stop |
| 6 | 28.6024 | 0.8 | 1.6336 / 23.6 | element 3 |
| 7 | 3.7998 | 0.48 | air |  |
| 8 | infinity | 1.7 | 1.53114 / 55.4 | element 4 |
| 9 | -5.2 | 0.22 | air |  |
| 10 | 4.8 | 1.8 | 1.53114 / 55.4 | element 5 |
| 11 | -98.1358 | 1.1 | air |  |
| 12 | -11.9493 | 1.1 | 1.6336 / 23.6 | element 6 |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.92185 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
