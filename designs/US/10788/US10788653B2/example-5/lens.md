# Camera lens, 11 elements, 25.756 mm, f/2.82

- lens: US10788653B2/example-5
- source: US10788653B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.756
- f_number: 2.82
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 25.756 mm at f/2.82, with a half field
of 19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.45838 | 2.48 | 1.8061 / 40.93 | element 1 |
| 2 | -566.43434 | 2.33 | air |  |
| 3 | 58.98162 | 1 | 1.53775 / 74.7 | element 2 |
| 4 | 11.45178 | 5.703 | air |  |
| 5 | 60.18258 | 3.39 | 1.91865 / 19.07 | element 3 |
| 6 | 375.07745 | 8.257 | air |  |
| 7 | infinity | 3.522 | air | stop |
| 8 | -17.73423 | 7.776 | 1.73492 / 39 | element 4 |
| 9 | 50.10187 | 3.397 | 1.59522 / 67.73 | element 5 |
| 10 | -20.4955 | 0.2 | air |  |
| 11 | -620.83841 | 2.219 | 1.75202 / 52.8 | element 6 |
| 12 | -27.63137 | 0.2 | air |  |
| 13 | 33.45951 | 2.3 | 1.53618 / 74.43 | element 7 |
| 14 | -189.93249 | 0.2 | air |  |
| 15 | 17.48574 | 2.417 | 1.52139 / 76.71 | element 8 |
| 16 | 46.71096 | 3.13 | air |  |
| 17 | 238.16661 | 1 | 1.85 / 22.5 | element 9 |
| 18 | 12.50698 | 9.272 | air |  |
| 19 | -3719.28107 | 2.531 | 1.95906 / 17.47 | element 10 |
| 20 | -33.97888 | 1.78 | air |  |
| 21 | -18.0497 | 7.396 | 1.65046 / 41.59 | element 11 |
| 22 | -16.90555 | 10 | air |  |
| 23 | infinity | 1 | 1.5168 / 64.2 |  |
| 24 | infinity | 3.848 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.756 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 14.508 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
