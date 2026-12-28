# Camera lens, 25 elements, 72.08 mm, f/2.9

- lens: US11287620B2/table-25
- source: US11287620B2
- example: Table 25, TABLE-US-00025 in text.md
- type: camera lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 2.9
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 25 elements with spherical surfaces only. The focal length is 72.08 mm at f/2.9,
with a half field of 16.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.592 | 2.7 | 1.85478 / 24.8 | element 1 |
| 2 | 125.729 | 10.64 | 1.497 / 81.6 | element 2 |
| 3 | -278.494 | 0.2 | air |  |
| 4 | 88.406 | 6.7 | 1.53775 / 74.7 | element 3 |
| 5 | 254.754 | 1.2 | air |  |
| 6 | 89.588 | 2.07 | 1.738 / 32.3 | element 4 |
| 7 | 48.571 | 1.3 | air |  |
| 8 | 52.655 | 8.97 | 1.618 / 63.4 | element 5 |
| 9 | -312547.76 | 2 | air |  |
| 10 | -425.796 | 1.37 | 1.76385 / 48.5 | element 6 |
| 11 | 33.583 | 3.9 | 1.84666 / 23.8 | element 7 |
| 12 | 56.336 | 16.03 | air |  |
| 13 | -118.862 | 1.33 | 1.741 / 52.7 | element 8 |
| 14 | 123.46 | 4.5 | air |  |
| 15 | -63.716 | 1.43 | 1.72916 / 54.1 | element 9 |
| 16 | 79.097 | 5.96 | 1.85478 / 24.8 | element 10 |
| 17 | -159.183 | 38.29 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | -2372.949 | 4.41 | 1.90043 / 37.4 | element 11 |
| 20 | -83.332 | 0.2 | air |  |
| 21 | 91.261 | 9.32 | 1.497 / 81.6 | element 12 |
| 22 | -47.098 | 1.63 | 2.001 / 29.1 | element 13 |
| 23 | -258.484 | 18.843 | air |  |
| 24 | 72.775 | 5.38 | 1.90043 / 37.4 | element 14 |
| 25 | -1116.604 | 0.2 | air |  |
| 26 | 2238.885 | 1.22 | 1.91082 / 35.2 | element 15 |
| 27 | 52.682 | 8.59 | 1.497 / 81.6 | element 16 |
| 28 | -88.227 | 3.003 | air |  |
| 29 | 44.376 | 7.9 | 1.497 / 81.6 | element 17 |
| 30 | -80.836 | 1.26 | 1.8044 / 39.6 | element 18 |
| 31 | 54.6 | 3.546 | air |  |
| 32 | 85.944 | 4.3 | 1.90366 / 31.3 | element 19 |
| 33 | -124.309 | 1.8 | air |  |
| 34 | 100.024 | 4.98 | 1.84666 / 23.8 | element 20 |
| 35 | -89.303 | 0.543 | air |  |
| 36 | -76.657 | 1.15 | 1.72 / 50.2 | element 21 |
| 37 | 27.2 | 6.5 | air |  |
| 38 | -45 | 1.13 | 1.6516 / 58.5 | element 22 |
| 39 | -88.138 | 4.223 | air |  |
| 40 | 84.857 | 5.07 | 1.70154 / 41.2 | element 23 |
| 41 | -166.669 | 2 | air |  |
| 42 | -900.972 | 8.46 | 1.6516 / 58.5 | element 24 |
| 43 | -26.886 | 1.32 | 2.001 / 29.1 | element 25 |
| 44 | -448.101 | 29.621 | air |  |
| 45 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 46 | infinity | 0.999351 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.61 | mm | 0.126 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.3 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
