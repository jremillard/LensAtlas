# Camera lens, 11 elements, 1 mm, f/1.91

- lens: US9612426B2/example-3
- source: US9612426B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.91
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 1 mm at f/1.91, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.924482 | 0.0816 | 1.84666 / 23.83 | element 1 |
| 2 | 2.650829 | 0.049 | air |  |
| 3 | 0.849021 | 0.066 | 1.59522 / 67.74 | element 2 |
| 4 | 1.944972 | 0.0013 | air |  |
| 5 | 0.56795 | 0.0831 | 1.59522 / 67.74 | element 3 |
| 6 | 0.744087 | 0.035 | air |  |
| 7 | 3.320346 | 0.0386 | 1.76182 / 26.52 | element 4 |
| 8 | 0.299526 | 0.0182 | air |  |
| 9 | 0.321067 | 0.1062 | 1.7725 / 49.6 | element 5 |
| 10 | -0.636875 | 0.014 | 1.673 / 38.15 | element 6 |
| 11 | 0.313129 | 0.084 | air |  |
| 12 | infinity | 0.0855 | air | stop |
| 13 | -0.302898 | 0.0141 | 1.84666 / 23.83 | element 7 |
| 14 | -1.014509 | 0.0653 | 1.92286 / 20.88 | element 8 |
| 15 | -0.433587 | 0.0703 | air |  |
| 16 | 3.5771 | 0.0845 | 1.7725 / 49.6 | element 9 |
| 17 | -0.615896 | 0.0406 | air |  |
| 18 | 1.628171 | 0.0812 | 1.59522 / 67.74 | element 10 |
| 19 | -0.597712 | 0.0193 | 1.58144 / 40.75 | element 11 |
| 20 | 5.179977 | 0.4532 | air |  |
| 21 | infinity | 0.0133 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0027 | air |  |
| 23 | infinity | 0.0173 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.0784 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
