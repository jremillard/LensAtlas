# Camera lens, 11 elements, 50.644 mm

- lens: US8593740B2/example-2
- source: US8593740B2
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.644
- f_number: not given
- half_field_deg: 34.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Retrofocus-type wide angle lens and camera
including the lens". It has 11 elements with spherical surfaces only. The focal length is 50.644 mm,
with a half field of 34.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.903 | 5.79 | 1.83481 / 42.7 | element 1 |
| 2 | 27.505 | 5.59 | air |  |
| 3 | 77.934 | 5.81 | 1.84666 / 23.8 | element 2 |
| 4 | 26.73 | 9.68 | air |  |
| 5 | 95.73 | 9.99 | 1.883 / 40.8 | element 3 |
| 6 | -47.642 | 9.99 | 1.48749 / 70.2 | element 4 |
| 7 | 33.802 | 10 | 1.816 / 46.6 | element 5 |
| 8 | 70.562 | 2.23 | air |  |
| 9 | -48.198 | 4.04 | 1.62041 / 60.3 | element 6 |
| 10 | -28.896 | 9.86 | air |  |
| 11 | infinity | 8 | air | stop |
| 12 | 33.642 | 5 | 1.84666 / 23.8 | element 7 |
| 13 | 46.383 | 6.66 | air |  |
| 14 | -261.75 | 1.29 | 1.7552 / 27.5 | element 8 |
| 15 | 27.778 | 12.63 | 1.497 / 81.5 | element 9 |
| 16 | -19.183 | 1.59 | 1.7 / 48.1 | element 10 |
| 17 | -43.227 | 0.2 | air |  |
| 18 | -118.58 | 3.49 | 1.83481 / 42.7 | element 11 |
| 19 | -50.249 | 61.402734 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.644 | mm | 0.203 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 61.403 | mm | 0.246 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
