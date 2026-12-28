# Camera lens, 10 elements, 16.577 mm, f/1.83

- lens: US11092788B2/example-4
- source: US11092788B2
- example: Example 4, TABLE-US-00011 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.577
- f_number: 1.83
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 16.577 mm at f/1.83, with a half field
of 29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.73034 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 16.15654 | 3.787 | air |  |
| 3 | -74.11989 | 1 | 1.92286 / 18.9 | element 2 |
| 4 | 41.06008 | 2 | air |  |
| 5 | -139.66763 | 5.301 | 1.95906 / 17.47 | element 3 |
| 6 | -46.85745 | 0.2 | air |  |
| 7 | 31.30068 | 4.5 | 1.90366 / 31.31 | element 4 |
| 8 | -49.17896 | 12.026 | air |  |
| 9 | infinity | 5.488 | air | stop |
| 10 | -11.36869 | 1 | 1.80518 / 25.42 | element 5 |
| 11 | -447.52834 | 0.994 | air |  |
| 12 | -29.37504 | 3 | 1.92286 / 18.9 | element 6 |
| 13 | -17.7461 | 0.5 | air |  |
| 14 | 337.20842 | 4.166 | 1.62041 / 60.29 | element 7 |
| 15 | -18.17366 | 0.2 | air |  |
| 16 | 91.60346 | 0.8 | 1.80809 / 22.76 | element 8 |
| 17 | 19.91817 | 4.798 | 1.497 / 81.54 | element 9 |
| 18 | -75.09727 | 0.3 | air |  |
| 19 | 29.58958 | 3 | 1.7725 / 49.6 | element 10 |
| 20 | 217.20301 | 10 | air |  |
| 21 | infinity | 1 | 1.5168 / 64.2 |  |
| 22 | infinity | 11.586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.577 | mm | 0.0663 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 22.245 | mm | 0.089 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.8 deg | 9.2 | mm | 0.184 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
