# Camera lens, 12 elements, 24.5 mm, f/2.9

- lens: US7643228B2/embodiment-7
- source: US7643228B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 2.9
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 12 elements with spherical surfaces only. The focal length is 24.5
mm at f/2.9, with a half field of 41.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.243 | 3.88 | 1.62 / 60.3 | element 1 |
| 2 | 252.73 | 0.15 | air |  |
| 3 | 41.127 | 1 | 1.885 / 41 | element 2 |
| 4 | 15.87 | 7.54 | air |  |
| 5 | 17.325 | 2.68 | 1.85 / 23 | element 3 |
| 6 | 23.812 | 4.21 | air |  |
| 7 | 24.185 | 0.9 | 1.8567 / 25.2 | element 4 |
| 8 | 11.353 | 2.28 | air |  |
| 9 | 40.705 | 2.5 | 1.8524 / 23.7 | element 5 |
| 10 | -104.354 | 0.15 | air |  |
| 11 | -198.801 | 4.5 | 1.5153 / 67.5 | element 6 |
| 12 | 30.45 | 4.68 | air |  |
| 13 | infinity | 0.15 | air | stop |
| 14 | 33.576 | 5.36 | 1.7891 / 40.1 | element 7 |
| 15 | -19.804 | 2.82 | air |  |
| 16 | -19.673 | 4 | 1.85 / 23 | element 8 |
| 17 | 31.003 | 0.6 | 1.6356 / 22.7 | element 9 |
| 18 | 134.602 | 0.05 | 1.5425 / 29.1 | element 10 |
| 19 | 42.978 | 1.11 | air |  |
| 20 | -69.862 | 2.46 | 1.487 / 70.4 | element 11 |
| 21 | -16.976 | 0.15 | air |  |
| 22 | 2113.644 | 2.82 | 1.6701 / 56.1 | element 12 |
| 23 | -25.957 | 37.989112 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
