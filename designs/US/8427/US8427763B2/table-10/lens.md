# Camera lens, 9 elements, 32 mm, f/1.2

- lens: US8427763B2/table-10
- source: US8427763B2
- example: Table 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 1.2
- half_field_deg: 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, optical device with lens system,
and method of manufacturing lens system". It has 9 elements with spherical surfaces only. The focal
length is 32 mm at f/1.2, with a half field of 14.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.1295 | 3.37 | 1.5924 / 68.36 | element 1 |
| 2 | 1436.3282 | 0.1 | air |  |
| 3 | 31.5479 | 3.39 | 1.5924 / 68.36 | element 2 |
| 4 | 112.1635 | 0.1 | air |  |
| 5 | 21.2165 | 5.13 | 1.816 / 46.62 | element 3 |
| 6 | 22.6838 | 2.49 | air |  |
| 7 | 91.6166 | 0.8 | 1.6477 / 33.79 | element 4 |
| 8 | 13.65 | 3.88 | air |  |
| 9 | infinity | 4.43 | air | stop |
| 10 | -13.6776 | 0.8 | 1.6989 / 30.13 | element 5 |
| 11 | 309.5468 | 6.84 | 1.883 / 40.76 | element 6 |
| 12 | -21.5615 | 0.1 | air |  |
| 13 | 184.5845 | 2.86 | 1.755 / 52.32 | element 7 |
| 14 | -44.1935 | 0.1 | air |  |
| 15 | 38.4025 | 5.26 | 1.883 / 40.76 | element 8 |
| 16 | -33.3169 | 4.61 | 1.7618 / 26.52 | element 9 |
| 17 | 68.0862 | 8.47 | air |  |
| 18 | infinity | 1 | 1.5168 / 64.1 |  |
| 19 | infinity | 1.5 | air |  |
| 20 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 21 | infinity | 0.4 | air |  |
| 22 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.95 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
