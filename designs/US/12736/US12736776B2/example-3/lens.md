# Wide-angle lens, 8 elements, 4.56 mm

- lens: US12736776B2/example-3
- source: US12736776B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: not given
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 8 elements with spherical surfaces only. The focal length is 4.56 mm, with a half field of
46.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.016 | 0.619 | 1.497 / 81.6 | element 1 |
| 2 | 6.033 | 0.104 | air |  |
| 3 | 8.076 | 0.22 | 1.68 / 18.2 | element 2 |
| 4 | 4.911 | 0.1 | air |  |
| 5 | 5.718 | 0.32 | 1.535 / 55.7 | element 3 |
| 6 | 25.735 | 0.363 | air |  |
| 7 | -456.166 | 0.22 | 1.68 / 18.2 | element 4 |
| 8 | -451.281 | 0.218 | air |  |
| 9 | -5.926 | 0.223 | 1.535 / 55.7 | element 5 |
| 10 | -6.658 | 0.172 | air |  |
| 11 | 3.794 | 0.313 | 1.614 / 25.9 | element 6 |
| 12 | 2.684 | 0.186 | air |  |
| 13 | 6.475 | 0.393 | 1.544 / 56 | element 7 |
| 14 | -3.098 | 0.762 | air |  |
| 15 | 21.089 | 0.3 | 1.535 / 55.7 | element 8 |
| 16 | 1.553 | 0.2 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.678 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
