# Camera lens, 6 elements, 14.03 mm

- lens: US7663814B2/example-1
- source: US7663814B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.03
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens system and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 14.03 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.62 behind surface 12, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.46 | 1.8 | 1.92286 / 18.9 | element 1 |
| 2 | -20.738 | 0.2 | air |  |
| 3 | 16.639 | 3.5 | 1.883 / 40.8 | element 2 |
| 4 | -2236.506 | 0.2 | air |  |
| 5 | 7.246 | 3.3 | 1.883 / 40.8 | element 3 |
| 6 | 12.927 | 0.44 | air |  |
| 7 | 21.777 | 1.45 | 1.92286 / 18.9 | element 4 |
| 8 | 4.343 | 1.53 | air |  |
| 9 | infinity | 0.2 | air |  |
| 10 | 8.188 | 1.73 | 1.788 / 47.4 | element 5 |
| 11 | 22.129 | 1.58 | 1.80518 / 25.4 | element 6 |
| 12 | 283.412 | 5.24 | air | , to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.03 | mm | 0.0561 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
