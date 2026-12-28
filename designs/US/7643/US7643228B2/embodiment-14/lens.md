# Camera lens, 12 elements, 24.48 mm, f/2.86

- lens: US7643228B2/embodiment-14
- source: US7643228B2
- example: Numerical Embodiment 14, TABLE-US-00020 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.48
- f_number: 2.86
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 12 elements with spherical surfaces only. The focal length is
24.48 mm at f/2.86, with a half field of 41.45 degrees.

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
| 1 | 82.826 | 3.49 | 1.62 / 60.3 | element 1 |
| 2 | 356.14 | 0.15 | air |  |
| 3 | 52.319 | 1 | 1.8823 / 38.8 | element 2 |
| 4 | 19.042 | 6.35 | air |  |
| 5 | 23.018 | 2.93 | 1.8549 / 24.6 | element 3 |
| 6 | 39.827 | 3.93 | air |  |
| 7 | 23.589 | 0.9 | 1.885 / 41 | element 4 |
| 8 | 11.029 | 4.03 | air |  |
| 9 | 67.716 | 3.48 | 1.8653 / 28.6 | element 5 |
| 10 | -104.585 | 1.9 | air |  |
| 11 | -89.294 | 6 | 1.5386 / 48.1 | element 6 |
| 12 | 100.213 | 1.63 | air |  |
| 13 | infinity | 0.18 | air | stop |
| 14 | 41.507 | 5.21 | 1.8125 / 46.6 | element 7 |
| 15 | -21.714 | 3.25 | air |  |
| 16 | -23.26 | 3 | 1.8539 / 24.2 | element 8 |
| 17 | 26.429 | 0.6 | 1.6356 / 22.7 | element 9 |
| 18 | 76.433 | 0.05 | 1.5648 / 20 | element 10 |
| 19 | 48.627 | 1.27 | air |  |
| 20 | -38.277 | 1.92 | 1.6142 / 60.6 | element 11 |
| 21 | -18.636 | 0.15 | air |  |
| 22 | 447.518 | 2.58 | 1.78 / 50 | element 12 |
| 23 | -29.043 | 38.004567 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.48 | mm | 0.0979 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
