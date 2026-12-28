# Camera lens, 10 elements, 1 mm, f/1.93

- lens: US9612426B2/example-4
- source: US9612426B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.93
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 1 mm at f/1.93, with a half field of
12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.33488 | 0.073 | 1.77751 / 32.25 | element 1 |
| 2 | -48.466927 | 0.0216 | air |  |
| 3 | 0.584839 | 0.0771 | 1.835 / 39.76 | element 2 |
| 4 | 0.931558 | 0.111 | air |  |
| 5 | 2.436491 | 0.0332 | 1.58001 / 40 | element 3 |
| 6 | 0.273881 | 0.0316 | air |  |
| 7 | 0.289272 | 0.1164 | 1.59522 / 67.74 | element 4 |
| 8 | -0.688525 | 0.0159 | 1.71691 / 29.15 | element 5 |
| 9 | 0.317666 | 0.0853 | air |  |
| 10 | infinity | 0.1057 | air | stop |
| 11 | -0.26737 | 0.018 | 1.84661 / 23.78 | element 6 |
| 12 | -0.592881 | 0.0478 | 1.92286 / 20.88 | element 7 |
| 13 | -0.348817 | 0.0013 | air |  |
| 14 | 3.009404 | 0.0782 | 1.72262 / 55.37 | element 8 |
| 15 | -0.511751 | 0.0755 | air |  |
| 16 | 2.16982 | 0.0744 | 1.497 / 81.54 | element 9 |
| 17 | -1.032234 | 0.0265 | 1.58144 / 40.75 | element 10 |
| 18 | -5.094944 | 0.5082 | air |  |
| 19 | infinity | 0.0133 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.0027 | air |  |
| 21 | infinity | 0.0172 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0784 | air | to the image |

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
