# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9261678B2/example-4
- source: US9261678B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field
of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.182362 | 0.4276 | 1.7725 / 49.6 | element 1 |
| 2 | 10.586104 | 0.0167 | air |  |
| 3 | 2.412517 | 0.0833 | 1.618 / 63.33 | element 2 |
| 4 | 1.19402 | 0.5554 | air |  |
| 5 | 3.776434 | 0.0833 | 1.80809 / 22.76 | element 3 |
| 6 | 1.05518 | 0.4698 | air |  |
| 7 | 8.581916 | 0.1611 | 1.497 / 81.54 | element 4 |
| 8 | 2.15546 | 0.642 | air |  |
| 9 | 27.767899 | 0.5554 | 1.8061 / 40.92 | element 5 |
| 10 | -0.98339 | 0.0833 | 1.71736 / 29.52 | element 6 |
| 11 | -8.928522 | 0.0167 | air |  |
| 12 | 38.523524 | 0.2277 | 1.84661 / 23.78 | element 7 |
| 13 | -4.432236 | 0.1444 | air |  |
| 14 | -2.77679 | 0.0833 | 1.83481 / 42.73 | element 8 |
| 15 | 2.109248 | 0.3665 | 1.84139 / 24.56 | element 9 |
| 16 | -3.168768 | 0.3432 | air |  |
| 17 | infinity | 0.1583 | air | stop |
| 18 | 1.273911 | 0.1444 | 1.51633 / 64.14 | element 10 |
| 19 | 1.666074 | 0.5337 | air |  |
| 20 | 3.540642 | 0.1388 | 1.80518 / 25.42 | element 11 |
| 21 | 1.139199 | 0.3999 | 1.497 / 81.54 | element 12 |
| 22 | -3.771142 | 0.0167 | air |  |
| 23 | 19.186606 | 0.4054 | 1.497 / 81.54 | element 13 |
| 24 | -1.162003 | 0.0833 | 1.80518 / 25.42 | element 14 |
| 25 | -3.172618 | 0.1327 | air |  |
| 26 | 9.15374 | 0.2999 | 1.72342 / 37.95 | element 15 |
| 27 | -3.753557 | 1.3884 | air |  |
| 28 | infinity | 0.1277 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.3654 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
