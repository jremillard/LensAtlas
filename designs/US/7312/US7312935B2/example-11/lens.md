# Camera lens, 7 elements, 50 mm, f/2.5

- lens: US7312935B2/example-11
- source: US7312935B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.5
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 7 elements with spherical surfaces only. The focal length is 50 mm at f/2.5, with
a half field of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.65 | 3.11 | 1.885 / 41 | element 1 |
| 2 | 49.625 | 1.42 | air |  |
| 3 | 16.286 | 3.91 | 1.5982 / 61.5 | element 2 |
| 4 | 66.101 | 1.8 | 1.6091 / 35.8 | element 3 |
| 5 | 10.547 | 4.22 | air |  |
| 6 | infinity | 3.88 | air | stop |
| 7 | -64.934 | 4 | 1.885 / 41 | element 4 |
| 8 | -23.648 | 0.76 | air |  |
| 9 | -14.556 | 0.88 | 1.5532 / 39.8 | element 5 |
| 10 | -10.69 | 2.09 | 1.8672 / 29.5 | element 6 |
| 11 | -59.251 | 5 | 1.885 / 41 | element 7 |
| 12 | -16.017 | 37.484455 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
