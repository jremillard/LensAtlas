# Camera lens, 4 elements, 10 mm

- lens: US4913535A/table-i
- source: US4913535A
- example: Table I, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Lockheed Missiles Space Company, Inc. from the patent "Apochromatic lens systems".
It has 4 elements with spherical surfaces only. The focal length is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.1467 | 0.06 | 1.52249 / 59.48 | element 1 |
| 2 | -41.1198 | 0.0005 | air |  |
| 3 | 15.1467 | 0.06 | 1.52249 / 59.48 | element 2 |
| 4 | -41.1198 | 0.0013 | 1.85044 / 17.35 | element 3 |
| 5 | 41.1198 | 0.06 | 1.52249 / 59.48 | element 4 |
| 6 | -15.1467 | 9.9153 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
