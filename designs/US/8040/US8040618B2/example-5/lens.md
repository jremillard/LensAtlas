# Camera lens, 6 elements, 4.53 mm, f/4

- lens: US8040618B2/example-5
- source: US8040618B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 4
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 4.53 mm at f/4,
with a half field of 29.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.89 | 2.2 | 1.90366 / 31.3 | element 1 |
| 2 | 2.841 | 3.49 | air |  |
| 3 | 132.4 | 1.6 | 1.84666 / 23.8 | element 2 |
| 4 | -5.986 | 1.4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -5.038 | 0.95 | 1.92286 / 18.9 | element 3 |
| 7 | 32.78 | 0.75 | air |  |
| 8 | -243.3 | 1.74 | 1.755 / 52.3 | element 4 |
| 9 | -5.319 | 0.2 | air |  |
| 10 | 8.582 | 2.22 | 1.788 / 47.4 | element 5 |
| 11 | -10.42 | 1.19 | air |  |
| 12 | -5.612 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -10 | 4.69 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
