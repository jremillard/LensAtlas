# Wide-angle lens, 7 elements, 1.25 mm

- lens: US7633688B2/example-6
- source: US7633688B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.25
- f_number: not given
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Imaging Corp. from the patent "Image forming optical system". It has 7
elements with spherical surfaces only. The focal length is 1.25 mm, with a half field of 105
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 105.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3535 | 1 | 1.7859 / 44.2 | element 1 |
| 2 | 4.0773 | 2.76 | air |  |
| 3 | 9.0859 | 1 | 1.6516 / 58.55 | element 2 |
| 4 | 2.7499 | 2.2 | air |  |
| 5 | -118.2435 | 1 | 1.62041 / 60.29 | element 3 |
| 6 | 3.9697 | 1 | air |  |
| 7 | 27.201 | 2.3 | 1.80518 / 25.42 | element 4 |
| 8 | -4.6638 | 1.698 | air |  |
| 9 | infinity | 1.442 | air | stop |
| 10 | 38.9491 | 1 | 1.78472 / 25.68 | element 5 |
| 11 | 2.7504 | 3.4 | 1.60311 / 60.64 | element 6 |
| 12 | -4.5678 | 0.2 | air |  |
| 13 | 7.0225 | 2 | 1.48749 / 70.23 | element 7 |
| 14 | -18.9282 | 1.379 | air |  |
| 15 | infinity | 2.081 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.52 | air |  |
| 17 | infinity | 0.52 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.25 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
