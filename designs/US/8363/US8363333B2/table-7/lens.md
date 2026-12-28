# Camera lens, 13 elements, 88 mm, f/2.9

- lens: US8363333B2/table-7
- source: US8363333B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 88
- f_number: 2.9
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 13
elements with spherical surfaces only. The focal length is 88 mm at f/2.9, with a half field of 21.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.475 | 4.2 | 1.834 / 37.3 | element 1 |
| 2 | 33.521 | 16.359 | air |  |
| 3 | 826.773 | 4.048 | 1.8042 / 46.5 | element 2 |
| 4 | -189.499 | 1.165 | air |  |
| 5 | 127.303 | 3.745 | 1.72916 / 54.7 | element 3 |
| 6 | 1173.435 | 0.1 | air |  |
| 7 | 61.131 | 4.369 | 1.48749 / 70.4 | element 4 |
| 8 | 176.636 | 4 | air |  |
| 9 | -236.104 | 1.5 | 1.651 / 56.2 | element 5 |
| 10 | 47.633 | 6.757 | air |  |
| 11 | -56.188 | 2.7 | 1.6398 / 34.6 | element 6 |
| 12 | 49.654 | 11.371 | 1.834 / 37.3 | element 7 |
| 13 | -49.586 | 19.052 | air |  |
| 14 | infinity | 30.688 | air | stop |
| 15 | 169.303 | 5.062 | 1.497 / 81.6 | element 8 |
| 16 | -75.857 | 0.1 | air |  |
| 17 | 71.42 | 6.892 | 1.618 / 63.4 | element 9 |
| 18 | -70.655 | 4 | 1.84666 / 23.8 | element 10 |
| 19 | 2036.631 | 2 | air |  |
| 20 | 147.175 | 1.5 | 1.744 / 44.9 | element 11 |
| 21 | 41.197 | 2.339 | air |  |
| 22 | 81.525 | 2 | 1.6968 / 55.5 | element 12 |
| 23 | 48.057 | 1.828 | air |  |
| 24 | 45.627 | 5.545 | 1.80518 / 25.5 | element 13 |
| 25 | 88.884 | 67.98655 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 88 | mm | 0.352 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.99 | mm | 0.272 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.6 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
