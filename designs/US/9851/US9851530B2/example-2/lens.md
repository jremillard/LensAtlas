# Camera lens, 12 elements, 35.018 mm, f/1.8

- lens: US9851530B2/example-2
- source: US9851530B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.018
- f_number: 1.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 35.018 mm at f/1.8, with a half field
of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.65122 | 3.5 | 1.883 / 40.76 | element 1 |
| 2 | -232.07002 | 0.1 | air |  |
| 3 | 108.09062 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 18.69234 | 1.776 | air |  |
| 5 | 21.04681 | 3.121 | 1.92286 / 18.9 | element 3 |
| 6 | 45.25263 | 6.424 | air |  |
| 7 | infinity | 2.019 | air | stop |
| 8 | -32.83587 | 0.75 | 1.69895 / 30.13 | element 4 |
| 9 | 60.03509 | 4.31 | air |  |
| 10 | -12.97209 | 1 | 1.92286 / 20.88 | element 5 |
| 11 | -415.73288 | 5.958 | 1.741 / 52.64 | element 6 |
| 12 | -18.37525 | 0.1 | air |  |
| 13 | -174.08885 | 4.416 | 2.00272 / 19.32 | element 7 |
| 14 | -29.05233 | 8.339 | air |  |
| 15 | 32.73181 | 6.449 | 1.497 / 81.61 | element 8 |
| 16 | -44.67042 | 0.75 | 1.883 / 40.76 | element 9 |
| 17 | -135.70383 | 21.346 | air |  |
| 18 | 34.77601 | 1.14 | 1.92119 / 23.96 | element 10 |
| 19 | 18.03657 | 6.005 | 1.497 / 81.54 | element 11 |
| 20 | 335.43687 | 2 | air |  |
| 21 | 71.51078 | 3 | 1.51633 / 64.14 | element 12 |
| 22 | 281.10027 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 15.375 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.018 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
