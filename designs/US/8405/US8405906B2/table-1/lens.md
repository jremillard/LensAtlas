# Camera lens, 18 elements, 71.4 mm, f/2.83

- lens: US8405906B2/table-1
- source: US8405906B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 2.83
- half_field_deg: 17.34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 71.4 mm at f/2.83, with a half field of 17.34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.345 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.3046 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 84.6206 | 10 | 1.58913 / 61.16 | element 2 |
| 3 | -768.6706 | 0.2 | air |  |
| 4 | 112.2198 | 7 | 1.5186 / 69.98 | element 3 |
| 5 | 760.7104 | 7.11 | air |  |
| 6 | -797.8831 | 2 | 1.816 / 46.62 | element 4 |
| 7 | 56.9896 | 8.07 | air |  |
| 8 | -63.7893 | 2 | 1.7432 / 49.31 | element 5 |
| 9 | 53.4139 | 6.51 | 1.84666 / 23.78 | element 6 |
| 10 | -576.4232 | 45.43 | air |  |
| 11 | -394.375 | 3 | 1.84666 / 23.78 | element 7 |
| 12 | -207.4593 | 0.1 | air |  |
| 13 | 145.4412 | 8.71 | 1.49782 / 82.52 | element 8 |
| 14 | -46.1432 | 2 | 1.71736 / 29.52 | element 9 |
| 15 | -82.4451 | 27.71 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 61.2996 | 5.88 | 1.62299 / 58.22 | element 10 |
| 18 | -189.9183 | 2 | 1.69895 / 30.13 | element 11 |
| 19 | 6085.4791 | 6.65 | air |  |
| 20 | 44.1247 | 7.96 | 1.49782 / 82.52 | element 12 |
| 21 | 240.1185 | 4.5 | air |  |
| 22 | -393.4342 | 7 | 1.84666 / 23.78 | element 13 |
| 23 | -55.6644 | 2 | 1.6228 / 57.03 | element 14 |
| 24 | 39.7431 | 4.72 | air |  |
| 25 | -83.3602 | 2 | 1.84666 / 23.78 | element 15 |
| 26 | 48.9943 | 3.82 | air |  |
| 27 | 427.3471 | 4.12 | 1.61293 / 36.96 | element 16 |
| 28 | -51.6607 | 0.1 | air |  |
| 29 | 146.5531 | 2 | 1.49782 / 82.52 | element 17 |
| 30 | 218.9414 | 24.35 | air |  |
| 31 | 53.4574 | 7.33 | 1.49782 / 82.52 | element 18 |
| 32 | -500 | 42.110991 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.345 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
