# Camera lens, 9 elements, 9 mm

- lens: US12771918B2/table-4
- source: US12771918B2
- example: Table 4, TABLE-US-00004 in text.md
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
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.351 | 4.211 | 1.731 / 40.3 | element 1 |
| 2 | 4.864 | 1.743 | air |  |
| 3 | -1407.538 | 1.165 | 1.531 / 55.9 | element 2 |
| 4 | 12.291 | 1.534 | air |  |
| 5 | -9.703 | 4.244 | 1.817 / 46.4 | element 3 |
| 6 | -11.233 | 0.394 | air |  |
| 7 | 9.668 | 1.956 | 1.531 / 55.9 | element 4 |
| 8 | 111.734 | 4.576 | air |  |
| 9 | infinity | 0.203 | air | stop |
| 10 | 14.149 | 3.253 | 1.595 / 67.5 | element 5 |
| 11 | -12.521 | 0.195 | air |  |
| 12 | -15.691 | 1.545 | 1.531 / 55.9 | element 6 |
| 13 | 33.445 | 0.207 | air |  |
| 14 | 13.191 | 3.881 | 1.603 / 65.2 | element 7 |
| 15 | -7.603 | 2.781 | 1.762 / 26.4 | element 8 |
| 16 | 30.215 | 1.243 | air |  |
| 17 | 13.789 | 4.502 | 1.59 / 60.9 | element 9 |
| 18 | -116.414 | 1.205 | air |  |
| 19 | infinity | 0.58 | 1.517 / 63.9 |  |
| 20 | infinity | 0.151 | air |  |
| 21 | infinity | 0.5 | 1.517 / 63.9 |  |
| 22 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
