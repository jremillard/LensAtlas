# Camera lens, 12 elements, 83.42 mm, f/1.46

- lens: US11402608B2/table-16
- source: US11402608B2
- example: Table 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.42
- f_number: 1.46
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 83.42 mm at f/1.46, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -184.081 | 3 | 1.53172 / 48.9 | element 1 |
| 2 | 104.088 | 1 | air |  |
| 3 | 89.756 | 12 | 1.43875 / 95 | element 2 |
| 4 | -1724.425 | 1.27 | air |  |
| 5 | 221.435 | 6.5 | 1.8042 / 46.5 | element 3 |
| 6 | 538.326 | 0.5 | air |  |
| 7 | 100.834 | 8.73 | 1.43875 / 95 | element 4 |
| 8 | -2765.032 | 22.45 | air |  |
| 9 | 46.774 | 6.38 | 1.883 / 40.8 | element 5 |
| 10 | 87.489 | 2.88 | air |  |
| 11 | 37.043 | 9.09 | 1.497 / 81.6 | element 6 |
| 12 | 163.588 | 1.08 | air |  |
| 13 | 191.57 | 2.5 | 1.673 / 38.3 | element 7 |
| 14 | 22.779 | 8.91 | air |  |
| 15 | infinity | 4.81 | air | stop |
| 16 | -42.372 | 1.3 | 1.673 / 38.3 | element 8 |
| 17 | 29.449 | 9.45 | 1.90043 / 37.4 | element 9 |
| 18 | -76.395 | 1.45 | air |  |
| 19 | -48.726 | 1.3 | 1.738 / 32.3 | element 10 |
| 20 | 35.168 | 8.08 | 1.83481 / 42.7 | element 11 |
| 21 | -63.837 | 0.25 | air |  |
| 22 | 222.558 | 3.27 | 1.7725 / 49.5 | element 12, asphere |
| 23 | -177.978 | 37.97 | air | asphere |
| 24 | infinity | 2 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.51805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -6.615E-07 | -7.014E-09 | 6.562E-12 | -3.779E-15 | -8.162E-18 |
| 23 | 0 | 1.789E-06 | -6.62E-09 | 1.089E-11 | -8.436E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.42 | mm | 0.334 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
