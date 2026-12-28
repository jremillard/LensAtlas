# Camera lens, 9 elements, 65.35 mm, f/2.91

- lens: US9952405B2/example-7
- source: US9952405B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.35
- f_number: 2.91
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 65.35 mm at f/2.91, with a half field of
24.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.9198 | 3.55 | 1.883 / 40.76 | element 1 |
| 2 | 72.972 | 0.2087 | air |  |
| 3 | 25.0232 | 5.44 | 1.48749 / 70.24 | element 2 |
| 4 | 359.6764 | 0.039 | air |  |
| 5 | 258.2155 | 1.88 | 1.60342 / 38.03 | element 3 |
| 6 | 16.5719 | 9.62 | air |  |
| 7 | infinity | 7.83 | air | stop |
| 8 | -20.2655 | 2.52 | 1.72825 / 28.46 | element 4 |
| 9 | -108.0074 | 5.44 | 1.7859 / 44.2 | element 5 |
| 10 | -33.1607 | 0.118 | air |  |
| 11 | -576.0779 | 5.44 | 1.7432 / 49.34 | element 6 |
| 12 | -38.002 | 2 | air |  |
| 13 | 1014.2223 | 5.02 | 1.6968 / 55.53 | element 7 |
| 14 | -52.2767 | 3.78 | 1.60342 / 38.03 | element 8 |
| 15 | -95.711 | 5.44 | air |  |
| 16 | -56.8129 | 2.51 | 1.51633 / 64.14 | element 9 |
| 17 | -448.9119 | 28 | air |  |
| 18 | infinity | 3 | 1.5168 / 64.2 |  |
| 19 | infinity | 1.9398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.35 | mm | 0.261 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.92 | mm | 0.128 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
