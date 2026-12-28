# Camera lens, 7 elements, 50 mm, f/2.5

- lens: US7312935B2/example-10
- source: US7312935B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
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
| 1 | 25.911 | 3.47 | 1.8727 / 32.3 | element 1 |
| 2 | 61.5 | 0.3 | air |  |
| 3 | 16.091 | 4.32 | 1.487 / 70.4 | element 2 |
| 4 | 111.986 | 1.81 | 1.6511 / 31.8 | element 3 |
| 5 | 10.821 | 4.38 | air |  |
| 6 | infinity | 3.92 | air | stop |
| 7 | -86.245 | 4.5 | 1.885 / 41 | element 4 |
| 8 | -24.5 | 1 | air |  |
| 9 | -13.585 | 1.8 | 1.8478 / 23.9 | element 5 |
| 10 | -46.465 | 0.8 | 1.6356 / 22.7 | element 6 |
| 11 | -29.218 | 4.77 | 1.885 / 41 | element 7 |
| 12 | -16.104 | 37.511574 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
