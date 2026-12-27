# Camera lens, 6 elements, 9 mm

- lens: US12771918B2/example-5
- source: US12771918B2
- example: Numerical Example 5, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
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
in-vehicle system". It has 6 elements with spherical surfaces only. The focal length is 9 mm.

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
| 1 | 9.017 | 4.238 | 1.809 / 40.4 | element 1 |
| 2 | 4.39 | 2.505 | air |  |
| 3 | 225.586 | 2.391 | 1.531 / 55.9 | element 2 |
| 4 | 13.458 | 2.896 | air |  |
| 5 | 26.978 | 4.494 | 1.805 / 46.4 | element 3 |
| 6 | -15.484 | 3.879 | air |  |
| 7 | infinity | 3.555 | air | stop |
| 8 | 10.445 | 2.93 | 1.531 / 55.9 | element 4 |
| 9 | -7.913 | 0.189 | air |  |
| 10 | -13.075 | 3.51 | 1.633 / 23.2 | element 5 |
| 11 | 9.321 | 1.31 | air |  |
| 12 | 10.051 | 4.491 | 1.59 / 60.9 | element 6 |
| 13 | -19.619 | 3.443 | air |  |
| 14 | infinity | 0.58 | 1.517 / 63.9 |  |
| 15 | infinity | 0.151 | air |  |
| 16 | infinity | 0.5 | 1.517 / 63.9 |  |
| 17 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
