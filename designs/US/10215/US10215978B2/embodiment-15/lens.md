# Eyepiece, 4 elements, 16.7 mm

- lens: US10215978B2/embodiment-15
- source: US10215978B2
- example: Embodiment 15, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.7
- f_number: not given
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by SHENZHEN NED OPTICS CO., LTD. from the patent "Eyepiece optical system with large
field-of-view angle and head-mounted display apparatus". It has 4 elements with spherical surfaces
only. The focal length is 16.7 mm, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.23 | 6.8 | 1.743 / 49.3 | element 1 |
| 2 | -10.04 | 1 | air |  |
| 3 | -5.17 | 1.2 | 1.689 / 31.1 | element 2 |
| 4 | 13.71 | 2.2 | air |  |
| 5 | 12.57 | 4.9 | 1.694 / 53.2 | element 3 |
| 6 | -18.89 | 0.2 | air |  |
| 7 | 15.06 | 4 | 1.623 / 58.1 | element 4 |
| 8 | 20 | 7.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.7 | mm | 0.0668 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
