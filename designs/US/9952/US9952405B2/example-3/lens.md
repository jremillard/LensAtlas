# Camera lens, 10 elements, 65.74 mm, f/2.88

- lens: US9952405B2/example-3
- source: US9952405B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.74
- f_number: 2.88
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 65.74 mm at f/2.88, with a half field
of 24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9959 | 4.58 | 1.83481 / 42.72 | element 1 |
| 2 | 67.981 | 0.2 | air |  |
| 3 | 24.4138 | 4.31 | 1.51633 / 64.14 | element 2 |
| 4 | 149.7073 | 0.039 | air |  |
| 5 | 140.7795 | 0.84 | 1.6398 / 34.47 | element 3 |
| 6 | 15.8829 | 10.1617 | air |  |
| 7 | infinity | 7.5 | air | stop |
| 8 | -18.1394 | 2.94 | 1.59282 / 68.62 | element 4 |
| 9 | -13.1502 | 1.27 | 1.5927 / 35.31 | element 5 |
| 10 | -66.667 | 0.27 | air |  |
| 11 | -54.1978 | 3.76 | 2.001 / 29.13 | element 6 |
| 12 | -35.0404 | 0.42 | air |  |
| 13 | -180.8773 | 4 | 1.7432 / 49.34 | element 7 |
| 14 | -38.7183 | 1.26 | air |  |
| 15 | infinity | 3.78 | 1.72916 / 54.68 | element 8 |
| 16 | -105.3546 | 2.53 | 1.68893 / 31.07 | element 9 |
| 17 | 209.9896 | 5.41 | air |  |
| 18 | 224.9639 | 3.78 | 1.883 / 40.8 | element 10 |
| 19 | -224.9639 | 30 | air |  |
| 20 | infinity | 3 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.9285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.74 | mm | 0.263 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 33.91 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
