# Camera lens, 4 elements, 33.6 mm

- lens: US11520120B2/lens-table-6
- source: US11520120B2
- example: Lens table 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and imaging apparatus and
accessory apparatus including the same". It has 4 elements with spherical surfaces only. The focal
length is 33.6 mm.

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
| 1 | infinity | 2 | air | stop |
| 2 | infinity | 1 | 1.516 / 64.1 |  |
| 3 | infinity | 2 | air |  |
| 4 | 8.58 | 3 | 1.569 / 56.4 | element 1 |
| 5 | -8.34 | 1 | 1.699 / 30.1 | element 2 |
| 6 | 30.74 | 4.5 | air |  |
| 7 | 16.91 | 2 | 1.755 / 27.5 | element 3 |
| 8 | -11.6 | 1.6 | air |  |
| 9 | -6.29 | 1.11 | 1.749 / 35.3 | element 4 |
| 10 | 14.75 | 14.03 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.6 | mm | 0.134 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
