# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7164544B2/example-3
- source: US7164544B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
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
| 3 | 131.852 | 8.56 | 1.71943 / 53 | element 1 |
| 4 | -346.555 | 0.15 | air |  |
| 5 | 72.296 | 6.28 | 1.60168 / 61.3 | element 2 |
| 6 | 148.006 | 1.39 | 1.70877 | element 3 |
| 7 | 244.534 | 2.79 | air |  |
| 8 | -3838.833 | 3.4 | 1.86248 / 27.4 | element 4 |
| 9 | 106.486 | 14.62 | air |  |
| 10 | 50.572 | 6.71 | 1.54721 / 51.1 | element 5 |
| 11 | 143.866 | 0.15 | air |  |
| 12 | 51.21 | 4 | 1.85 / 23 | element 6 |
| 13 | 34.493 | 10.79 | air |  |
| 14 | infinity | 1.67 | air | stop |
| 15 | 74.863 | 9.03 | 1.64171 / 32.5 | element 7 |
| 16 | -738.691 | 2 | 1.885 / 41 | element 8 |
| 17 | 54.049 | 29.05 | air |  |
| 18 | 179.692 | 2.4 | 1.85 / 23 | element 9 |
| 19 | 32.167 | 6.33 | 1.56211 / 42.8 | element 10 |
| 20 | -46.491 | 0.15 | air |  |
| 21 | 390.958 | 4.6 | 1.85 / 23 | element 11 |
| 22 | -30.396 | 2.4 | 1.81818 / 46 | element 12 |
| 23 | 37.035 | 4.93 | air |  |
| 24 | -24.978 | 2.4 | 1.78 / 50 | element 13 |
| 25 | -38.861 | 7.69 | air |  |
| 26 | 73.09 | 7.16 | 1.64039 / 32.7 | element 14 |
| 27 | -32.869 | 2.4 | 1.85 / 23 | element 15 |
| 28 | -73.397 | 65.458899 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
