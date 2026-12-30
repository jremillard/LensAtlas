# Camera lens, 11 elements, 50.709 mm

- lens: US8593740B2/example-4
- source: US8593740B2
- example: Example 4, in text.md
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
| 1 | 51.852 | 9.68 | 1.83481 / 42.7 | element 1 |
| 2 | 26.581 | 3.83 | air |  |
| 3 | 56.498 | 4.31 | 1.84666 / 23.8 | element 2 |
| 4 | 22.887 | 7.76 | air |  |
| 5 | 89.771 | 8.68 | 1.70154 / 41.2 | element 3 |
| 6 | -38.728 | 9.67 | 1.48749 / 70.2 | element 4 |
| 7 | 35.91 | 10 | 1.6935 / 50.8 | element 5 |
| 8 | 183.36 | 2.91 | air |  |
| 9 | -60.124 | 4.08 | 1.62041 / 60.3 | element 6 |
| 10 | -28.18 | 12.1 | air |  |
| 11 | infinity | 7.91 | air | stop |
| 12 | 29.271 | 4.99 | 1.84666 / 23.8 | element 7 |
| 13 | 36.134 | 6.74 | air |  |
| 14 | -357.31 | 1.3 | 1.69895 / 30.1 | element 8 |
| 15 | 24.245 | 13 | 1.497 / 81.5 | element 9 |
| 16 | -18.299 | 1.59 | 1.7 / 48.1 | element 10 |
| 17 | -38.147 | 0.2 | air |  |
| 18 | -98.268 | 2.7 | 1.83481 / 42.7 | element 11 |
| 19 | -59.786 | 61.47671 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.709 | mm | 0.203 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 61.477 | mm | 0.246 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
