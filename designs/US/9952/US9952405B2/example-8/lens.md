# Camera lens, 9 elements, 66.52 mm, f/2.9

- lens: US9952405B2/example-8
- source: US9952405B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 66.52
- f_number: 2.9
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 66.52 mm at f/2.9, with a half field of
24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.5849 | 3.55 | 1.883 / 40.76 | element 1 |
| 2 | 77.5887 | 0.21 | air |  |
| 3 | 25.6004 | 5.44 | 1.48749 / 70.24 | element 2 |
| 4 | 634.8097 | 0.0383 | air |  |
| 5 | 400.858 | 1.88 | 1.60342 / 38.03 | element 3 |
| 6 | 17.1994 | 8.79 | air |  |
| 7 | infinity | 9.21 | air | stop |
| 8 | -21.3086 | 2.51 | 1.72825 / 28.46 | element 4 |
| 9 | -181.9249 | 0.42 | air |  |
| 10 | -312.712 | 5.44 | 1.7859 / 44.2 | element 5 |
| 11 | -32.0629 | 0.12 | air |  |
| 12 | -396.9838 | 5.44 | 1.788 / 47.37 | element 6 |
| 13 | -49.4639 | 2.1 | air |  |
| 14 | 1125.9577 | 5.44 | 1.6968 / 55.53 | element 7 |
| 15 | -49.1602 | 3.78 | 1.60342 / 38.03 | element 8 |
| 16 | -86.586 | 5.44 | air |  |
| 17 | -53.9136 | 2.51 | 1.51633 / 64.14 | element 9 |
| 18 | -1130.4433 | 28 | air |  |
| 19 | infinity | 3 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.4694 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.52 | mm | 0.266 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 30.45 | mm | 0.122 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
