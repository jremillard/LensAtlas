# Wide-angle lens, 11 elements, 4.098 mm, f/1.8

- lens: US9638890B2/example-2
- source: US9638890B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.098
- f_number: 1.8
- half_field_deg: 49.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 4.098 mm at f/1.8, with a half
field of 49.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.95221 | 3.26 | 1.51633 / 64.14 | element 1 |
| 2 | 48.44357 | 0.1 | air |  |
| 3 | 14.66909 | 1 | 1.71299 / 53.87 | element 2 |
| 4 | 6.31383 | 3.005 | air |  |
| 5 | 32.14966 | 0.8 | 1.71299 / 53.87 | element 3 |
| 6 | 5.98668 | 2.559 | air |  |
| 7 | -17.64405 | 5 | 1.8 / 25 | element 4 |
| 8 | -20.49538 | 0.1 | air |  |
| 9 | 18.73879 | 1.387 | 1.8 / 26.36 | element 5 |
| 10 | 8.85934 | 0.449 | air |  |
| 11 | 11.36478 | 4.5 | 1.79999 / 29.9 | element 6 |
| 12 | -56.36876 | 3.324 | air |  |
| 13 | infinity | 2.08 | air | stop |
| 14 | -42.91383 | 4.204 | 1.74734 / 53.27 | element 7 |
| 15 | -12.08141 | 0.1 | air |  |
| 16 | 29.86304 | 2.702 | 1.618 / 63.33 | element 8 |
| 17 | -8.45189 | 0.837 | 1.9 / 25.62 | element 9 |
| 18 | -29.05389 | 0.1 | air |  |
| 19 | 13.25979 | 0.81 | 1.50736 / 53.64 | element 10 |
| 20 | 6.37036 | 3.036 | 1.497 / 81.54 | element 11 |
| 21 | -64.28962 | 5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.694 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.098 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
