# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7164544B2/example-7
- source: US7164544B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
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
| 3 | 141.718 | 8.48 | 1.6921 / 54.6 | element 1 |
| 4 | -300.981 | 0.15 | air |  |
| 5 | 69.712 | 7.54 | 1.57006 / 63.2 | element 2 |
| 6 | 201.29 | 0.39 | 2.30377 | element 3 |
| 7 | 237.036 | 2.83 | air |  |
| 8 | -2755.213 | 3.4 | 1.86309 / 27.7 | element 4 |
| 9 | 104.369 | 14.07 | air |  |
| 10 | 49.329 | 7.09 | 1.5509 / 45.1 | element 5 |
| 11 | 144.149 | 0.15 | air |  |
| 12 | 49.353 | 4 | 1.85 / 23 | element 6 |
| 13 | 33.679 | 11.16 | air |  |
| 14 | infinity | 1.61 | air | stop |
| 15 | 74.687 | 8.61 | 1.65355 / 31.6 | element 7 |
| 16 | -606.849 | 2 | 1.885 / 41 | element 8 |
| 17 | 53.605 | 28.29 | air |  |
| 18 | 139.465 | 2.4 | 1.85 / 23 | element 9 |
| 19 | 32.762 | 6.41 | 1.57141 / 41.1 | element 10 |
| 20 | -51.644 | 0.15 | air |  |
| 21 | 740.343 | 4.31 | 1.84492 / 26.4 | element 11 |
| 22 | -34.934 | 2.4 | 1.78 / 50 | element 12 |
| 23 | 38.787 | 4.84 | air |  |
| 24 | -27.519 | 2.4 | 1.62 / 60.3 | element 13 |
| 25 | -44.237 | 9.68 | air |  |
| 26 | 63.437 | 6.3 | 1.56293 / 42.6 | element 14 |
| 27 | -43.809 | 2.4 | 1.885 / 41 | element 15 |
| 28 | -100.524 | 65.453895 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
