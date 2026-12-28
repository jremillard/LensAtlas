# Camera lens, 6 elements, 4.75 mm, f/2.8

- lens: US8040618B2/example-3
- source: US8040618B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 2.8
- half_field_deg: 28.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 4.75 mm at f/2.8,
with a half field of 28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.24 | 2.1 | 1.90366 / 31.3 | element 1 |
| 2 | 2.841 | 1.95 | air |  |
| 3 | 18.38 | 2.15 | 1.84666 / 23.8 | element 2 |
| 4 | -6.547 | 0.78 | air |  |
| 5 | infinity | 1.02 | air | stop |
| 6 | -9.186 | 0.7 | 1.92286 / 18.9 | element 3 |
| 7 | 15.73 | 0.75 | air |  |
| 8 | infinity | 2.2 | 1.713 / 53.9 | element 4 |
| 9 | -5.53 | 0.2 | air |  |
| 10 | 9.193 | 2.52 | 1.788 / 47.4 | element 5 |
| 11 | -9.193 | 1.09 | air |  |
| 12 | -5.876 | 0.65 | 1.92286 / 18.9 | element 6 |
| 13 | -17.48 | 4.93 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
