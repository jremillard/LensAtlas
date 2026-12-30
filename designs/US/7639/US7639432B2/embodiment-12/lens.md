# Camera lens, 5 elements, 3.258 mm

- lens: US7639432B2/embodiment-12
- source: US7639432B2
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.258
- f_number: not given
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and camera system including the
same lens". It has 5 elements with spherical surfaces only. The focal length is 3.258 mm, with a
half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.6 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5564 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 2.6051 | 3.55 | air |  |
| 3 | -98.26 | 1.79 | 1.83481 / 42.7 | element 2 |
| 4 | -18.956 | 2.6 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 16.1605 | 2.2 | 1.7725 / 49.6 | element 3 |
| 7 | -6.7361 | 0.2 | air |  |
| 8 | 5.5592 | 2.91 | 1.58313 / 59.4 | element 4 |
| 9 | -4 | 0.8 | 1.84666 / 23.8 | element 5 |
| 10 | 18.2799 | 0.5 | air |  |
| 11 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 12 | infinity | 2.648 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.258 | mm | 0.013 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
