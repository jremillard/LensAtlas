# Telephoto lens, 15 elements, 294 mm, f/4.14

- lens: US7164544B2/example-5
- source: US7164544B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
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
| 3 | 112.548 | 9.52 | 1.55843 / 64 | element 1 |
| 4 | -335.76 | 0.15 | air |  |
| 5 | 61.421 | 5.87 | 1.62227 / 60.1 | element 2 |
| 6 | 95.489 | 4.57 | 1.6959 | element 3 |
| 7 | 499.7 | 0.92 | air |  |
| 8 | 1587.38 | 3.4 | 1.85 / 23 | element 4 |
| 9 | 45.822 | 4.14 | air |  |
| 10 | 44.645 | 8.35 | 1.7118 / 51 | element 5 |
| 11 | 118.575 | 4.51 | air |  |
| 12 | 34.739 | 4.81 | 1.62 / 60.3 | element 6 |
| 13 | 28.293 | 21.32 | air |  |
| 14 | infinity | 2.63 | air | stop |
| 15 | 93.808 | 4.14 | 1.7186 / 27.5 | element 7 |
| 16 | -126.099 | 2 | 1.885 / 41 | element 8 |
| 17 | 51.473 | 20.82 | air |  |
| 18 | 87.907 | 2.4 | 1.85 / 23 | element 9 |
| 19 | 31.11 | 7.22 | 1.59105 / 38.1 | element 10 |
| 20 | -47.939 | 0.15 | air |  |
| 21 | 175.369 | 4.58 | 1.84876 / 23 | element 11 |
| 22 | -38.666 | 2.4 | 1.885 / 41 | element 12 |
| 23 | 31.994 | 5.72 | air |  |
| 24 | -24.511 | 2.4 | 1.78 / 50 | element 13 |
| 25 | -39.09 | 3.79 | air |  |
| 26 | 60.515 | 7.83 | 1.61268 / 35.4 | element 14 |
| 27 | -29.65 | 2.4 | 1.85 / 23 | element 15 |
| 28 | -66.516 | 65.623624 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
