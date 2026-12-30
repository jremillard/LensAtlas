# Camera lens, 8 elements, 4.53 mm

- lens: US12601893B2/example-2
- source: US12601893B2
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 8 elements with spherical surfaces only. The focal length is 4.53 mm.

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
| 1 | 1.998 | 0.631 | 1.544 / 56 | element 1 |
| 2 | 6.204 | 0.093 | air |  |
| 3 | 10.74 | 0.21 | 1.68 / 18.2 | element 2 |
| 4 | 5.113 | 0.116 | air |  |
| 5 | 6.315 | 0.342 | 1.535 / 55.7 | element 3 |
| 6 | 225.509 | 0.313 | air |  |
| 7 | 70.236 | 0.212 | 1.68 / 18.2 | element 4 |
| 8 | 34.089 | 0.161 | air |  |
| 9 | -4.693 | 0.275 | 1.535 / 55.7 | element 5 |
| 10 | -4.22 | 0.199 | air |  |
| 11 | 7.304 | 0.28 | 1.614 / 25.9 | element 6 |
| 12 | 3.448 | 0.193 | air |  |
| 13 | 6.346 | 0.46 | 1.567 / 37.4 | element 7 |
| 14 | -2.968 | 0.555 | air |  |
| 15 | 21.615 | 0.4 | 1.535 / 55.7 | element 8 |
| 16 | 1.506 | 0.2 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
