# Camera lens, 10 elements, 65.46 mm, f/2.87

- lens: US9952405B2/example-2
- source: US9952405B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65.46
- f_number: 2.87
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 65.46 mm at f/2.87, with a half field
of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.8182 | 3.58 | 1.95375 / 32.32 | element 1 |
| 2 | 72.8369 | 0.29 | air |  |
| 3 | 24.3719 | 4.49 | 1.51633 / 64.14 | element 2 |
| 4 | 178.2414 | 0.039 | air |  |
| 5 | 147.5914 | 1.53 | 1.69895 / 30.13 | element 3 |
| 6 | 17.1429 | 8.81 | air |  |
| 7 | infinity | 9.29 | air | stop |
| 8 | -20.9076 | 2.85 | 1.59282 / 68.62 | element 4 |
| 9 | -14.2322 | 1.27 | 1.5927 / 35.31 | element 5 |
| 10 | -93.3345 | 0.5 | air |  |
| 11 | -55.8489 | 3.36 | 2.001 / 29.13 | element 6 |
| 12 | -35.3295 | 0.42 | air |  |
| 13 | -959.4877 | 4.21 | 1.7432 / 49.34 | element 7 |
| 14 | -38.52 | 1.68 | air |  |
| 15 | infinity | 4.2 | 1.72916 / 54.68 | element 8 |
| 16 | -71.1866 | 2.53 | 1.5927 / 35.31 | element 9 |
| 17 | -167.994 | 5.88 | air |  |
| 18 | -93.3352 | 4.2 | 1.6727 / 32.1 | element 10 |
| 19 | -247.0457 | 30 | air |  |
| 20 | infinity | 3 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.9221 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.46 | mm | 0.262 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 33.9 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
