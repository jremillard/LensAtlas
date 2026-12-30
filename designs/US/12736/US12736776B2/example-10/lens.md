# Wide-angle lens, 8 elements, 4.32 mm

- lens: US12736776B2/example-10
- source: US12736776B2
- example: Example 10, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: not given
- half_field_deg: 48.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 8 elements with spherical surfaces only. The focal length is 4.32 mm, with a half field of
48.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 48.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.97 | 0.748 | 1.497 / 81.6 | element 1 |
| 2 | 6.51 | 0.1 | air |  |
| 3 | 7.685 | 0.21 | 1.755 / 27.5 | element 2 |
| 4 | 5.137 | 0.22 | air |  |
| 5 | 33.136 | 0.21 | 1.517 / 64.2 | element 3 |
| 6 | 31.079 | 0.1 | air |  |
| 7 | 7.665 | 0.304 | 1.744 / 44.9 | element 4 |
| 8 | 15.263 | 0.399 | air |  |
| 9 | 7.033 | 0.238 | 1.567 / 37.4 | element 5 |
| 10 | 4.547 | 0.253 | air |  |
| 11 | 6.013 | 0.491 | 1.544 / 56 | element 6 |
| 12 | -3.869 | 0.157 | air |  |
| 13 | -7.049 | 0.21 | 1.635 / 24 | element 7 |
| 14 | -14.417 | 0.945 | air |  |
| 15 | 50.007 | 0.38 | 1.535 / 55.7 | element 8 |
| 16 | 1.78 | 0.25 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.175 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
