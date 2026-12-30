# Camera lens, 3 elements, 19.6 mm

- lens: US11520120B2/lens-table-2
- source: US11520120B2
- example: Lens table 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus and
accessory apparatus including the same". It has 3 elements with spherical surfaces only. The focal
length is 19.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air | stop |
| 2 | infinity | 1 | 1.516 / 64.1 |  |
| 3 | infinity | 1.2 | air |  |
| 4 | 7 | 3.38 | 1.67 / 47.2 | element 1 |
| 5 | -5.59 | 3.97 | 1.72 / 34.7 | element 2 |
| 6 | 4.86 | 1.67 | air |  |
| 7 | 8.75 | 1.28 | 1.744 / 44.8 | element 3 |
| 8 | -1010.98 | 11.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.6 | mm | 0.0784 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
