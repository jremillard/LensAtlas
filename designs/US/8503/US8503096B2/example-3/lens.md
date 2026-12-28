# Camera lens, 10 elements, 12.298 mm, f/1.86

- lens: US8503096B2/example-3
- source: US8503096B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.298
- f_number: 1.86
- half_field_deg: 41.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 10 elements with spherical surfaces only. The focal length is
12.298 mm at f/1.86, with a half field of 41.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3302 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.8727 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 11.2002 | 5.7433 | air |  |
| 3 | 39.1419 | 1.2 | 1.48749 / 70.4 | element 2 |
| 4 | 15.8172 | 9.22 | air |  |
| 5 | 40.1902 | 5.8 | 1.48749 / 70.4 | element 3 |
| 6 | -17.3659 | 0.25 | air |  |
| 7 | 16.9963 | 2.2344 | 1.92286 / 20.9 | element 4 |
| 8 | 23.3304 | 0.15 | air |  |
| 9 | 14.2718 | 0.9 | 1.48749 / 70.4 | element 5 |
| 10 | 9.4987 | 5.6 | air |  |
| 11 | infinity | 4.1422 | air | stop |
| 12 | -13.2003 | 0.77 | 1.90348 / 23.3 | element 6 |
| 13 | 54.1653 | 3.555 | 1.83481 / 42.7 | element 7 |
| 14 | -16.7149 | 0.15 | air |  |
| 15 | 46.7482 | 2.9861 | 1.83481 / 42.7 | element 8 |
| 16 | -37.7357 | 1.51 | air |  |
| 17 | 29.0412 | 0.8 | 1.84666 / 23.8 | element 9 |
| 18 | 15.1552 | 5.1969 | air |  |
| 19 | 27.8857 | 3.8129 | 1.719 / 53.1 | element 10 |
| 20 | -71.1132 | 16.556928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2982 | mm | 0.0492 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.55704 | mm | 0.0662 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3302 deg | 9.63 | mm | 0.193 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
