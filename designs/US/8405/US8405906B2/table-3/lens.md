# Camera lens, 18 elements, 71.4 mm, f/3.02

- lens: US8405906B2/table-3
- source: US8405906B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71.4
- f_number: 3.02
- half_field_deg: 17.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus, and method
for manufacturing zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 71.4 mm at f/3.02, with a half field of 17.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.355 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.9995 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 84.7209 | 10 | 1.58913 / 61.16 | element 2 |
| 3 | -834.212 | 0.2 | air |  |
| 4 | 117.08 | 7 | 1.5186 / 69.98 | element 3 |
| 5 | 678.4791 | 3.67 | air |  |
| 6 | -1546.1457 | 2 | 1.816 / 46.62 | element 4 |
| 7 | 56.8411 | 8.98 | air |  |
| 8 | -62.6006 | 2 | 1.7432 / 49.31 | element 5 |
| 9 | 56.2242 | 6.73 | 1.84666 / 23.78 | element 6 |
| 10 | -404.4946 | 45.46 | air |  |
| 11 | -205.668 | 3 | 1.84666 / 23.78 | element 7 |
| 12 | -134.1959 | 0.1 | air |  |
| 13 | 135.3115 | 8.69 | 1.49782 / 82.52 | element 8 |
| 14 | -49.3413 | 2 | 1.71736 / 29.52 | element 9 |
| 15 | -91.3408 | 32.22 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 43.801 | 2 | 1.79504 / 28.54 | element 10 |
| 18 | 30.3927 | 7.39 | 1.62299 / 58.22 | element 11 |
| 19 | 240.2602 | 13.61 | air |  |
| 20 | 39.4652 | 5.65 | 1.49782 / 82.52 | element 12 |
| 21 | -746.3544 | 3 | air |  |
| 22 | -283.5358 | 3.25 | 1.84666 / 23.78 | element 13 |
| 23 | -48.1954 | 2 | 1.734 / 51.48 | element 14 |
| 24 | 40.8414 | 4.2 | air |  |
| 25 | -143.8841 | 2 | 1.85026 / 32.35 | element 15 |
| 26 | 37.3475 | 7.99 | air |  |
| 27 | -461.0082 | 3.3 | 1.58267 / 46.47 | element 16 |
| 28 | -67.5637 | 0.1 | air |  |
| 29 | 52.9042 | 4.62 | 1.49782 / 82.52 | element 17 |
| 30 | 500 | 17.34 | air |  |
| 31 | 70.3832 | 5.75 | 1.49782 / 82.52 | element 18 |
| 32 | -500 | 42.139398 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71.4 | mm | 0.286 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.1 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.355 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
