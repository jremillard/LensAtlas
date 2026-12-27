# Camera lens, 6 elements, 4.8 mm

- lens: US9453988B2/example-4
- source: US9453988B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.8 mm.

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
| 1 | 18.9973 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.7393 | 2.79978 | air |  |
| 3 | 8.3494 | 3.80004 | 1.83481 / 42.7 | element 2 |
| 4 | -7.7315 | 0.2 | air |  |
| 5 | infinity | 0.80018 | air | stop |
| 6 | -4.7516 | 1.27018 | 1.642 / 22 | element 3 |
| 7 | 166.8241 | 2 | 1.53391 / 55.9 | element 4 |
| 8 | -3.8513 | 0.22002 | air |  |
| 9 | 8.073 | 2.9412 | 1.53391 / 55.9 | element 5 |
| 10 | -4.5384 | 1.10002 | 1.642 / 22 | element 6 |
| 11 | 29.9978 | 0.1 | air |  |
| 12 | infinity | 1 | 1.5168 / 64.2 |  |
| 13 | infinity | 2.76917 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
