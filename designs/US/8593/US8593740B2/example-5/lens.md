# Camera lens, 11 elements, 50.709 mm

- lens: US8593740B2/example-5
- source: US8593740B2
- example: Example 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.709
- f_number: not given
- half_field_deg: 34.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Retrofocus-type wide angle lens and camera
including the lens". It has 11 elements with spherical surfaces only. The focal length is 50.709 mm,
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
| 1 | 53.45 | 7.15 | 1.83481 / 42.7 | element 1 |
| 2 | 26.92 | 2.96 | air |  |
| 3 | 44.48 | 4.48 | 1.84666 / 23.8 | element 2 |
| 4 | 22.41 | 7.08 | air |  |
| 5 | 124.3 | 9.52 | 1.6393 / 44.9 | element 3 |
| 6 | -35.87 | 9.99 | 1.48749 / 70.2 | element 4 |
| 7 | 39.13 | 10 | 1.65844 / 50.9 | element 5 |
| 8 | -11600 | 3.71 | air |  |
| 9 | -61.82 | 4.01 | 1.62041 / 60.3 | element 6 |
| 10 | -28.89 | 13.9 | air |  |
| 11 | infinity | 8.14 | air | stop |
| 12 | 26.81 | 4.99 | 1.84666 / 23.8 | element 7 |
| 13 | 30.42 | 6.16 | air |  |
| 14 | -277.9 | 1.29 | 1.6398 / 34.5 | element 8 |
| 15 | 22.35 | 14 | 1.497 / 81.5 | element 9 |
| 16 | -16.64 | 1.59 | 1.6393 / 44.9 | element 10 |
| 17 | -39.88 | 0.2 | air |  |
| 18 | -87.65 | 2.32 | 1.83481 / 42.7 | element 11 |
| 19 | -60.61 | 61.19771 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.709 | mm | 0.203 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 61.198 | mm | 0.245 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
