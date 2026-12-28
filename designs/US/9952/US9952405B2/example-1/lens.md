# Camera lens, 10 elements, 62.12 mm, f/2.87

- lens: US9952405B2/example-1
- source: US9952405B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 62.12
- f_number: 2.87
- half_field_deg: 25.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 62.12 mm at f/2.87, with a half field
of 25.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.3262 | 4.23 | 1.95375 / 32.32 | element 1 |
| 2 | 66.8687 | 0.13 | air |  |
| 3 | 21.5069 | 5.21 | 1.48749 / 70.24 | element 2 |
| 4 | 111.0969 | 0.05 | air |  |
| 5 | 92.4044 | 1.6 | 1.69895 / 30.13 | element 3 |
| 6 | 15.4525 | 7.908 | air |  |
| 7 | infinity | 10.211 | air | stop |
| 8 | -18.1789 | 2.36 | 1.59282 / 68.62 | element 4 |
| 9 | -15.633 | 1.05 | 1.5927 / 35.31 | element 5 |
| 10 | -39.9853 | 0.68 | air |  |
| 11 | -59.5014 | 2.96 | 1.788 / 47.37 | element 6 |
| 12 | -32.4883 | 0.1 | air |  |
| 13 | -93.3949 | 3.65 | 1.816 / 46.62 | element 7 |
| 14 | -32.4022 | 1.26 | air |  |
| 15 | 200.7689 | 6.93 | 1.6968 / 55.53 | element 8 |
| 16 | -42.01 | 1.47 | 1.60342 / 38.03 | element 9 |
| 17 | infinity | 4.87 | air |  |
| 18 | -85.0921 | 1.44 | 1.51633 / 64.14 | element 10 |
| 19 | -328.1791 | 30 | air |  |
| 20 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.8182 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 62.12 | mm | 0.248 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 32.96 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
