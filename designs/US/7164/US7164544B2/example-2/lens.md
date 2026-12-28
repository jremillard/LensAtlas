# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7164544B2/example-2
- source: US7164544B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 294 mm at
f/4.14, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.586 / 58.6 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 145.785 | 7.78 | 1.66196 / 56.7 | element 1 |
| 4 | -409.049 | 1.26 | 1.78927 | element 2 |
| 5 | -225.467 | 0.15 | air |  |
| 6 | 79.549 | 6.24 | 1.63119 / 59.2 | element 3 |
| 7 | 189.549 | 5.19 | air |  |
| 8 | -231.046 | 3.4 | 1.85 / 23 | element 4 |
| 9 | 205.144 | 25.48 | air |  |
| 10 | 83.098 | 6.53 | 1.60363 / 40 | element 5 |
| 11 | -503.582 | 0.15 | air |  |
| 12 | 52.453 | 4 | 1.85 / 23 | element 6 |
| 13 | 35.937 | 10.06 | air |  |
| 14 | infinity | 0.91 | air | stop |
| 15 | 54.529 | 4.69 | 1.65301 / 31.6 | element 7 |
| 16 | 288.972 | 2 | 1.885 / 41 | element 8 |
| 17 | 42.732 | 28.15 | air |  |
| 18 | 123.421 | 2.4 | 1.85 / 23 | element 9 |
| 19 | 32.856 | 7.01 | 1.61831 / 34.8 | element 10 |
| 20 | -57.494 | 0.15 | air |  |
| 21 | 181.625 | 3.65 | 1.77638 / 25.2 | element 11 |
| 22 | -70.687 | 2.4 | 1.86287 / 42.5 | element 12 |
| 23 | 39.43 | 5.3 | air |  |
| 24 | -29.062 | 2.4 | 1.53724 / 65.6 | element 13 |
| 25 | -69.241 | 3.31 | air |  |
| 26 | 68.42 | 6.07 | 1.61596 / 35 | element 14 |
| 27 | -47.67 | 2.4 | 1.885 / 41 | element 15 |
| 28 | -112.533 | 65.391128 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
