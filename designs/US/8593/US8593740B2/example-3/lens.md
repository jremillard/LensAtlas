# Camera lens, 11 elements, 50.69 mm

- lens: US8593740B2/example-3
- source: US8593740B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.69
- f_number: not given
- half_field_deg: 34.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Retrofocus-type wide angle lens and camera
including the lens". It has 11 elements with spherical surfaces only. The focal length is 50.69 mm,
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
| 1 | 47.215 | 9.99 | 1.83481 / 42.7 | element 1 |
| 2 | 27.409 | 4.46 | air |  |
| 3 | 69.14 | 3.37 | 1.84666 / 23.8 | element 2 |
| 4 | 23.853 | 9.31 | air |  |
| 5 | 90.753 | 9.99 | 1.762 / 40.1 | element 3 |
| 6 | -41.981 | 10 | 1.48749 / 70.2 | element 4 |
| 7 | 36.067 | 10 | 1.757 / 47.8 | element 5 |
| 8 | 107.35 | 1.61 | air |  |
| 9 | -51.859 | 3.94 | 1.62041 / 60.3 | element 6 |
| 10 | -28.544 | 10.3 | air |  |
| 11 | infinity | 7.68 | air | stop |
| 12 | 30.634 | 5 | 1.84666 / 23.8 | element 7 |
| 13 | 41.579 | 6.73 | air |  |
| 14 | -365.39 | 1.29 | 1.7552 / 27.5 | element 8 |
| 15 | 25.245 | 12.8 | 1.497 / 81.5 | element 9 |
| 16 | -18.678 | 1.59 | 1.6935 / 50.8 | element 10 |
| 17 | -41.375 | 0.2 | air |  |
| 18 | -117.41 | 3.2 | 1.83481 / 42.7 | element 11 |
| 19 | -54.649 | 61.431474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.69 | mm | 0.203 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 61.431 | mm | 0.246 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
