# Camera lens, 6 elements, 4.79 mm

- lens: US9453988B2/example-8
- source: US9453988B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.79
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.79 mm.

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
| 1 | 18.9746 | 0.90003 | 1.755 / 52.3 | element 1 |
| 2 | 3.65 | 2.65514 | air |  |
| 3 | 8.7989 | 4.52 | 1.83481 / 42.7 | element 2 |
| 4 | -7.3926 | 0.20003 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | -25.8058 | 0.8 | 1.614 / 25.5 | element 3 |
| 7 | 3.7433 | 0.47001 | air |  |
| 8 | 31.2579 | 1.7 | 1.51103 / 55.2 | element 4 |
| 9 | -4.1022 | 0.22 | air |  |
| 10 | 4.7307 | 1.7 | 1.51103 / 55.2 | element 5 |
| 11 | -97.9996 | 1.1 | air |  |
| 12 | -11.6006 | 1.1 | 1.614 / 25.5 | element 6 |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 1 | 1.516 / 64.2 |  |
| 15 | infinity | 2.65493 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.79 | mm | 0.0192 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
