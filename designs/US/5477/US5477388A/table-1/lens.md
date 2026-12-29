# Wide-angle lens, 10 elements, 100 mm

- lens: US5477388A/table-1
- source: US5477388A
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has
10 elements with spherical surfaces only. The focal length is 100 mm, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 736.951 | 5.49 | 1.77279 / 49.45 | element 1 |
| 2 | 99.559 | 105.968 | air |  |
| 3 | 227.925 | 26.847 | 1.77279 / 45.45 | element 2 |
| 4 | 86.498 | 106.517 | 1.60342 / 38.03 | element 3 |
| 5 | 848.627 | 1.647 | air |  |
| 6 | 159.826 | 43.924 | 1.60342 / 38.03 | element 4 |
| 7 | -6698.393 | 16.471 | air |  |
| 8 | -3216.17 | 19.766 | 1.57501 / 41.42 | element 5 |
| 9 | -58.39 | 10.981 | 1.7481 / 52.3 | element 6 |
| 10 | -210.44 | 11.53 | air |  |
| 11 | -283.318 | 28.002 | 1.80411 / 46.55 | element 7 |
| 12 | -104.074 | 5.49 | 1.80518 / 25.35 | element 8 |
| 13 | 333.225 | 7.686 | air |  |
| 14 | -226.181 | 14.824 | 1.62041 / 60.14 | element 9 |
| 15 | -93.959 | 1.098 | air |  |
| 16 | 458.139 | 19.217 | 1.62041 / 60.14 | element 10 |
| 17 | -219.467 | 205.941 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_element1 | focal length of element 1 in air |  | -150 | mm | 1.2 | printed | lens table of Table 1 in text.md |
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
