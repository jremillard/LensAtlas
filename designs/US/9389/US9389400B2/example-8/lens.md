# Camera lens, 23 elements, 51.514 mm, f/2.88

- lens: US9389400B2/example-8
- source: US9389400B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.514
- f_number: 2.88
- half_field_deg: 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 51.514 mm at f/2.88, with a half field of
15.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.4785 | 2.39 | 1.801 / 34.97 | element 1 |
| 2 | 75.71759 | 7.85 | 1.497 / 81.54 | element 2 |
| 3 | -338.62836 | 0.2 | air |  |
| 4 | 67.27723 | 6.6 | 1.43875 / 94.94 | element 3 |
| 5 | 706.55071 | 0.2 | air |  |
| 6 | 67.16666 | 4.95 | 1.497 / 81.54 | element 4 |
| 7 | 287.4615 | 1.199 | air |  |
| 8 | 98.1837 | 5.71 | 1.72047 / 34.71 | element 5 |
| 9 | -49.05401 | 1.55 | 1.6223 / 53.17 | element 6 |
| 10 | 24.62771 | 6.235 | air |  |
| 11 | -75.51985 | 1.26 | 1.497 / 81.54 | element 7 |
| 12 | 25.58057 | 5.388 | 1.84661 / 23.88 | element 8 |
| 13 | 106.72525 | 3.704 | air |  |
| 14 | -31.24101 | 1.25 | 1.91082 / 35.25 | element 9 |
| 15 | 268.03486 | 14.153 | air |  |
| 16 | -521.95122 | 2.95 | 1.801 / 34.97 | element 10 |
| 17 | -44.70833 | 0.1 | air |  |
| 18 | 73.37158 | 4.31 | 1.618 / 63.33 | element 11 |
| 19 | -43.22381 | 1.15 | 1.80518 / 25.42 | element 12 |
| 20 | infinity | 26.71 | air |  |
| 21 | infinity | 1.3 | air | stop |
| 22 | 27.81729 | 6.868 | 1.497 / 81.54 | element 13 |
| 23 | -57.84476 | 0.15 | air |  |
| 24 | 34.09999 | 2.55 | 1.65412 / 39.68 | element 14 |
| 25 | 102.68991 | 1.61 | air |  |
| 26 | -54.83237 | 1.21 | 1.90366 / 31.31 | element 15 |
| 27 | 23.14151 | 5.662 | 1.497 / 81.54 | element 16 |
| 28 | -87.93105 | 2.5 | air |  |
| 29 | 372.91281 | 3.771 | 1.80518 / 25.42 | element 17 |
| 30 | -24.31863 | 0.95 | 1.58913 / 61.13 | element 18 |
| 31 | 36.29877 | 3.256 | air |  |
| 32 | -44.08151 | 1.05 | 1.801 / 34.97 | element 19 |
| 33 | 60.80519 | 3.831 | air |  |
| 34 | 50.53032 | 5.748 | 1.8 / 29.84 | element 20 |
| 35 | -39.43779 | 4 | air |  |
| 36 | 48.86127 | 8.012 | 1.48749 / 70.24 | element 21 |
| 37 | -26.40743 | 1.31 | 1.80518 / 25.42 | element 22 |
| 38 | -86.68447 | 3.157 | air |  |
| 39 | -27.7077 | 1.31 | 1.91082 / 35.25 | element 23 |
| 40 | -44.10429 | 24.901 | air |  |
| 41 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 42 | infinity | 2.000197 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.514 | mm | 0.206 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
