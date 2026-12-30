# Projection lens, 11 elements, 58.862 mm, f/4.2

- lens: US5539579A/table-5
- source: US5539579A
- example: Table 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.862
- f_number: 4.2
- half_field_deg: 31.2
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens
assembly and projection display apparatus". It has 11 elements with spherical surfaces only. The
focal length is 58.862 mm at f/4.2, with a half field of 31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the e line too.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.256 | 2 | 1.70557 / 40.9 | element 1 |
| 2 | 49.921 | 16.5 | air |  |
| 3 | -1601.424 | 6.8 | 1.76168 / 27.3 | element 2 |
| 4 | -129.048 | 0.3 | air |  |
| 5 | 71.798 | 2 | 1.7469 / 49 | element 3 |
| 6 | 36.504 | 35.69 | air |  |
| 7 | -38.887 | 2 | 1.7469 / 51.9 | element 4 |
| 8 | -63.978 | 0.3 | air |  |
| 9 | 334.693 | 9.75 | 1.51977 / 51.9 | element 5 |
| 10 | -46.609 | 0.54 | air |  |
| 11 | 107.775 | 2 | 1.6966 / 53.1 | element 6 |
| 12 | 22.829 | 8 | 1.60718 / 37.8 | element 7 |
| 13 | 57.573 | 68.35 | air |  |
| 14 | -147.456 | 2 | 1.79192 / 25.5 | element 8 |
| 15 | 335.277 | 8.5 | 1.51825 / 63.8 | element 9 |
| 16 | -66.175 | 0.32 | air |  |
| 17 | -301.023 | 7 | 1.48915 / 70.3 | element 10 |
| 18 | -91.04 | 0.21 | air |  |
| 19 | 2681.391 | 8.5 | 1.48915 / 70.3 | element 11 |
| 20 | -102.594 | 169.494893 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.862 | mm | 0.235 | printed | lens table of Table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 169.492 | mm | 0.678 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: The text says that the refractive index is at the e line.
