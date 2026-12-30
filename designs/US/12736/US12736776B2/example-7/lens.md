# Wide-angle lens, 8 elements, 4.54 mm

- lens: US12736776B2/example-7
- source: US12736776B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: not given
- half_field_deg: 46.65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 8 elements with spherical surfaces only. The focal length is 4.54 mm, with a half field of
46.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 46.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.957 | 0.676 | 1.497 / 81.6 | element 1 |
| 2 | 5.738 | 0.125 | air |  |
| 3 | 7.453 | 0.22 | 1.68 / 18.2 | element 2 |
| 4 | 4.658 | 0.119 | air |  |
| 5 | 6.529 | 0.305 | 1.535 / 55.7 | element 3 |
| 6 | 37.725 | 0.346 | air |  |
| 7 | -57.373 | 0.226 | 1.65 / 21.5 | element 4 |
| 8 | 124.486 | 0.309 | air |  |
| 9 | 5.858 | 0.272 | 1.567 / 37.4 | element 5 |
| 10 | 4.151 | 0.264 | air |  |
| 11 | 6.121 | 0.393 | 1.544 / 56 | element 6 |
| 12 | -4.457 | 0.15 | air |  |
| 13 | -6.12 | 0.22 | 1.635 / 24 | element 7 |
| 14 | -6.225 | 0.845 | air |  |
| 15 | 26.246 | 0.28 | 1.535 / 55.7 | element 8 |
| 16 | 1.652 | 0.25 | air |  |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
