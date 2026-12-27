# Camera lens, 10 elements, 9 mm

- lens: US12771918B2/table-2
- source: US12771918B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 10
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
in-vehicle system". It has 10 elements with spherical surfaces only. The focal length is 9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.034 | 3.972 | 1.531 / 55.9 | element 1 |
| 2 | 3.986 | 2.35 | air |  |
| 3 | 76.596 | 2.067 | 1.906 / 34.9 | element 2 |
| 4 | 11.822 | 1.326 | air |  |
| 5 | 65.308 | 2.375 | 1.717 / 47.7 | element 3 |
| 6 | -11.392 | 0.258 | air |  |
| 7 | -12.411 | 2.345 | 1.531 / 55.9 | element 4 |
| 8 | -18.665 | 0.433 | air |  |
| 9 | infinity | 0.159 | air | stop |
| 10 | 13.922 | 2.493 | 1.531 / 55.9 | element 5 |
| 11 | -173.627 | 2.332 | air |  |
| 12 | 18.111 | 1.104 | 1.531 / 55.9 | element 6 |
| 13 | 13.081 | 0.42 | air |  |
| 14 | 13.975 | 2.377 | 1.538 / 74.4 | element 7 |
| 15 | -11.091 | 0.609 | air |  |
| 16 | 62.838 | 4.537 | 1.595 / 67.5 | element 8 |
| 17 | -7.665 | 2.313 | 1.762 / 26.4 | element 9 |
| 18 | 26.064 | 0.192 | air |  |
| 19 | 18.024 | 3.976 | 1.531 / 55.9 | element 10 |
| 20 | 52.123 | 1.784 | air |  |
| 21 | infinity | 0.58 | 1.517 / 63.9 |  |
| 22 | infinity | 0.151 | air |  |
| 23 | infinity | 0.5 | 1.517 / 63.9 |  |
| 24 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
