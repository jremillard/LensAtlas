# Camera lens, 20 elements, 72.08 mm, f/4.1

- lens: US11287620B2/table-33
- source: US11287620B2
- example: Table 33, TABLE-US-00033 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 4.1
- half_field_deg: 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 20 elements with spherical surfaces only. The focal length is 72.08 mm at f/4.1,
with a half field of 16.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.757 | 4 | 1.48749 / 70.2 | element 1 |
| 2 | -2773.131 | 0.2 | air |  |
| 3 | 103.049 | 1.5 | 1.7495 / 35.3 | element 2 |
| 4 | 56.571 | 7.4 | 1.497 / 81.6 | element 3 |
| 5 | infinity | 2.95 | air |  |
| 6 | 68.207 | 1.2 | 1.90043 / 37.4 | element 4 |
| 7 | 38 | 7.5 | 1.58313 / 59.4 | element 5 |
| 8 | -280.407 | 2 | air |  |
| 9 | -209.874 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 26.762 | 2 | air |  |
| 11 | 27.082 | 2 | 1.84666 / 23.8 | element 7 |
| 12 | 45.797 | 16.46 | air |  |
| 13 | -55.344 | 1.2 | 1.755 / 52.3 | element 8 |
| 14 | 50.834 | 3.66 | 1.85478 / 24.8 | element 9 |
| 15 | -300 | 1.82 | air |  |
| 16 | -43.73 | 1.2 | 1.62299 / 58.2 | element 10 |
| 17 | -40130.232 | 21.84 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 111.055 | 4.307 | 1.883 / 40.8 | element 11 |
| 20 | -80.378 | 0.2 | air |  |
| 21 | 41.051 | 5.891 | 1.48749 / 70.2 | element 12 |
| 22 | -47.843 | 1.2 | 2.001 / 29.1 | element 13 |
| 23 | -418.179 | 3.821 | air |  |
| 24 | 47.946 | 5.07 | 1.59282 / 68.6 | element 14 |
| 25 | -92.822 | 1 | 1.90366 / 31.3 | element 15 |
| 26 | 37.216 | 0.3 | air |  |
| 27 | 32.262 | 5.943 | 1.61405 / 55 | element 16 |
| 28 | -84.092 | 5 | air |  |
| 29 | 635.248 | 3 | 1.85025 / 30 | element 17 |
| 30 | -25.936 | 1 | 1.804 / 46.5 | element 18 |
| 31 | 41.076 | 9.946 | air |  |
| 32 | 75.873 | 3.127 | 1.83481 / 42.7 | element 19 |
| 33 | -194.544 | 9.066 | air |  |
| 34 | -21.491 | 1.2 | 1.734 / 51.5 | element 20 |
| 35 | -36.089 | 45.636 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | 1.002888 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00033 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 47.62 | mm | 0.19 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
