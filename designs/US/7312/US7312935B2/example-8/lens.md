# Camera lens, 6 elements, 100 mm, f/3

- lens: US7312935B2/example-8
- source: US7312935B2
- example: Numerical Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3, with a
half field of 18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.721 | 7.59 | 1.885 / 41 | element 1 |
| 2 | 162.194 | 0.15 | air |  |
| 3 | 37.531 | 6.8 | 1.811 / 46.7 | element 2 |
| 4 | 74.835 | 3 | 1.6356 / 22.7 | element 3 |
| 5 | 212.059 | 8.01 | 1.85 / 23 | element 4 |
| 6 | 23.371 | 10.71 | air |  |
| 7 | infinity | 15.69 | air | stop |
| 8 | -29.589 | 7.53 | 1.85 / 23 | element 5 |
| 9 | -40.187 | 0.15 | air |  |
| 10 | 357.666 | 7.71 | 1.6947 / 54.4 | element 6 |
| 11 | -60.971 | 46.310712 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
