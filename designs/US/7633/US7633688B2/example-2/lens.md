# Wide-angle lens, 6 elements, 1.28 mm

- lens: US7633688B2/example-2
- source: US7633688B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.28
- f_number: not given
- half_field_deg: 91.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Imaging Corp. from the patent "Image forming optical system". It has 6
elements with spherical surfaces only. The focal length is 1.28 mm, with a half field of 91.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 91.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5023 | 1 | 1.6516 / 58.55 | element 1 |
| 2 | 2.875 | 3.511 | air |  |
| 3 | -47.1155 | 1 | 1.62041 / 60.29 | element 2 |
| 4 | 2.7853 | 2.448 | air |  |
| 5 | 31.8922 | 2.6 | 1.80518 / 25.42 | element 3 |
| 6 | -4.9596 | 1.45 | air |  |
| 7 | infinity | 0.99 | air | stop |
| 8 | -13.4649 | 1 | 1.80518 / 25.42 | element 4 |
| 9 | 2.587 | 3.2 | 1.62041 / 60.29 | element 5 |
| 10 | -4.5451 | 0.2 | air |  |
| 11 | 6.4859 | 2.6 | 1.48749 / 70.23 | element 6 |
| 12 | -7.0124 | 1.5 | air |  |
| 13 | infinity | 2 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.28 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
