# Camera lens, 6 elements, 4.74 mm, f/4.79

- lens: US8040618B2/example-7
- source: US8040618B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 4.79
- half_field_deg: 28.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus using
imaging lens". It has 6 elements with spherical surfaces only. The focal length is 4.74 mm at
f/4.79, with a half field of 28.55 degrees.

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
| 1 | 7.473 | 2.1 | 1.90366 / 31.3 | element 1 |
| 2 | 2.859 | 2.4 | air |  |
| 3 | 23.61 | 2.39 | 1.84666 / 23.8 | element 2 |
| 4 | -6.424 | 0.25 | air |  |
| 5 | infinity | 0.94 | air | stop |
| 6 | -5.257 | 0.7 | 1.92286 / 18.9 | element 3 |
| 7 | 30.52 | 0.75 | air |  |
| 8 | infinity | 2.22 | 1.713 / 53.9 | element 4 |
| 9 | -5.106 | 0.2 | air |  |
| 10 | 8.422 | 2.4 | 1.788 / 47.4 | element 5 |
| 11 | -8.422 | 1.12 | air |  |
| 12 | -4.998 | 0.65 | 1.92286 / 18.9 | element 6 |
| 13 | -15.48 | 4.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
