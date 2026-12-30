# Camera lens, 10 elements, 85.01 mm, f/1.44

- lens: US8498063B2/lens-table-1
- source: US8498063B2
- example: Lens table 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85.01
- f_number: 1.44
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 10
elements with spherical surfaces only. The focal length is 85.01 mm at f/1.44.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.561 | 10.986 | 1.618 / 63.4 | element 1 |
| 2 | -592.244 | 0.1 | air |  |
| 3 | 47.31 | 7.463 | 1.8042 / 46.5 | element 2 |
| 4 | 122.837 | 2.314 | air |  |
| 5 | 991.103 | 4.142 | 1.69895 / 30.1 | element 3 |
| 6 | 30.284 | 0.988 | air |  |
| 7 | 32.912 | 8.768 | 1.497 / 81.6 | element 4 |
| 8 | 238.182 | 3.925 | air |  |
| 9 | -402.507 | 4.086 | 1.84666 / 23.8 | element 5 |
| 10 | -58.134 | 1.5 | 1.744 / 44.9 | element 6 |
| 11 | 32.003 | 14.065 | air |  |
| 12 | infinity | 8.783 | air | stop |
| 13 | 93.377 | 1.5 | 1.69895 / 30.1 | element 7 |
| 14 | 45.475 | 6.079 | 1.8042 / 46.5 | element 8 |
| 15 | -64.139 | 6.131 | air |  |
| 16 | 32.411 | 3.061 | 1.7725 / 49.6 | element 9 |
| 17 | 49.321 | 1.911 | air |  |
| 18 | -2041.322 | 1.3 | 1.72825 / 28.3 | element 10 |
| 19 | 48.072 | 19.447 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.522 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.01 | mm | 0.34 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
