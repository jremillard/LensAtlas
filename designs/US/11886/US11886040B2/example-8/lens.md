# Camera lens, 8 elements, 16.8 mm, f/1.08

- lens: US11886040B2/example-8
- source: US11886040B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.8
- f_number: 1.08
- half_field_deg: 28.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.8 mm at f/1.08, with a half field of 28.75
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.97057 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 28.23134 | 17.58719 | air |  |
| 3 | 112.953 | 3 | 1.72 / 50.2 | element 2 |
| 4 | 38.95661 | 26.90056 | air |  |
| 5 | -464.01498 | 20 | 1.58313 / 59.4 | element 3 |
| 6 | -51.46885 | 0.5 | air |  |
| 7 | 44.35132 | 10 | 1.755 / 52.3 | element 4 |
| 8 | -319.69725 | 7 | air |  |
| 9 | infinity | 16.99804 | air | stop |
| 10 | -22.31631 | 3 | 1.92286 / 18.9 | element 5 |
| 11 | 62.08359 | 3 | air |  |
| 12 | 108.4712 | 10 | 1.801 / 35 | element 6 |
| 13 | -28.13742 | 0.1 | air |  |
| 14 | 48.56699 | 8 | 1.8061 / 40.9 | element 7, asphere |
| 15 | -46.34674 | 1.71479 | air | asphere |
| 16 | -73.2507 | 2 | 1.95906 / 17.5 | element 8 |
| 17 | 3430.06956 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 3.06647 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 2.8676829E-05 | -6.9069272E-06 | 1.0716272E-07 | -7.5124722E-09 |
| 15 | 0 | 3.38965E-05 | 2.1968088E-06 | -2.3263762E-07 | 7.4935461E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.8 | mm | 0.0672 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.44 | mm | 0.0818 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
