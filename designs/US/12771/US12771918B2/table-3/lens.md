# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/table-3
- source: US12771918B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
in-vehicle system". It has 9 elements with spherical surfaces only. The focal length is 9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.336 | 3.531 | 1.69 / 30.9 | element 1 |
| 2 | 6.897 | 0.945 | air |  |
| 3 | 19.842 | 2.214 | 1.633 / 23.2 | element 2 |
| 4 | 7.804 | 2.12 | air |  |
| 5 | -9.323 | 4.463 | 1.789 / 47.2 | element 3 |
| 6 | -9.581 | 4.084 | air |  |
| 7 | infinity | 0.197 | air | stop |
| 8 | 8.688 | 1.417 | 1.531 / 55.9 | element 4 |
| 9 | -74.462 | 2.083 | air |  |
| 10 | 14.942 | 2.202 | 1.528 / 76.1 | element 5 |
| 11 | -9.472 | 0.197 | air |  |
| 12 | -11.417 | 1.301 | 1.531 / 55.9 | element 6 |
| 13 | 8.575 | 0.56 | air |  |
| 14 | 8.446 | 3.761 | 1.595 / 67.5 | element 7 |
| 15 | -6.751 | 1.001 | 1.762 / 26.4 | element 8 |
| 16 | 11.985 | 0.204 | air |  |
| 17 | 11.566 | 2.979 | 1.694 / 52.7 | element 9 |
| 18 | -89.403 | 1.201 | air |  |
| 19 | infinity | 0.58 | 1.517 / 63.9 |  |
| 20 | infinity | 0.151 | air |  |
| 21 | infinity | 0.5 | 1.517 / 63.9 |  |
| 22 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
