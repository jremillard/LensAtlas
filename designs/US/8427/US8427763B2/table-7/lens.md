# Camera lens, 9 elements, 32 mm, f/1.2

- lens: US8427763B2/table-7
- source: US8427763B2
- example: Table 7, TABLE-US-00007 in text.md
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
| 1 | 40.3452 | 3.29 | 1.497 / 81.54 | element 1 |
| 2 | 223.9692 | 0.1 | air |  |
| 3 | 28.3068 | 3.84 | 1.5924 / 68.36 | element 2 |
| 4 | 127.2352 | 0.1 | air |  |
| 5 | 20.6648 | 5.85 | 1.816 / 46.62 | element 3 |
| 6 | 23.4794 | 1.55 | air |  |
| 7 | 46.6282 | 1.47 | 1.6727 / 32.1 | element 4 |
| 8 | 11.4452 | 4.07 | air |  |
| 9 | infinity | 5.02 | air | stop |
| 10 | -12.5129 | 1 | 1.6989 / 30.13 | element 5 |
| 11 | 77.833 | 6.92 | 1.883 / 40.76 | element 6 |
| 12 | -21.0744 | 0.1 | air |  |
| 13 | 174.0421 | 3.16 | 1.755 / 52.32 | element 7 |
| 14 | -39.3712 | 0.1 | air |  |
| 15 | 34.3162 | 4.76 | 1.883 / 40.76 | element 8 |
| 16 | -36.3229 | 1.3 | 1.7618 / 26.52 | element 9 |
| 17 | 61.422 | 8.64 | air |  |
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
| f | focal length |  | 32 | mm | 0.128 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.95 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
