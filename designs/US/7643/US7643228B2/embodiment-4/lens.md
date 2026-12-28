# Telephoto lens, 16 elements, 294 mm, f/4.14

- lens: US7643228B2/embodiment-4
- source: US7643228B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 16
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
including optical system". It has 16 elements with spherical surfaces only. The focal length is 294
mm at f/4.14, with a half field of 4.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.3 | 1.586 / 58.6 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | 155.141 | 8.31 | 1.5797 / 62.6 | element 1 |
| 4 | -266.2 | 1.5 | 1.6959 / 17.7 | element 2 |
| 5 | -167.163 | 0.05 | 1.5425 / 29 | element 3 |
| 6 | -220.744 | 0.15 | air |  |
| 7 | 92.229 | 7.11 | 1.5387 / 65.5 | element 4 |
| 8 | 532.897 | 3.14 | air |  |
| 9 | -269.965 | 3.4 | 1.8654 / 28.7 | element 5 |
| 10 | 130.581 | 0.15 | air |  |
| 11 | 84.739 | 8.54 | 1.4873 / 70.4 | element 6 |
| 12 | -562.348 | 19.08 | air |  |
| 13 | 41.082 | 3 | 1.487 / 70.4 | element 7 |
| 14 | 36.019 | 10.63 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | infinity | 4 | air |  |
| 17 | 169.956 | 3.76 | 1.7498 / 26.2 | element 8 |
| 18 | -111.526 | 2 | 1.8819 / 38.5 | element 9 |
| 19 | 81.708 | 31.37 | air |  |
| 20 | 93.664 | 1.6 | 1.85 / 23 | element 10 |
| 21 | 28.356 | 6.58 | 1.6279 / 42 | element 11 |
| 22 | -61.505 | 0.15 | air |  |
| 23 | infinity | 0 | air |  |
| 24 | 78.718 | 6.43 | 1.861 / 26.8 | element 12 |
| 25 | -42.7 | 1.5 | 1.7568 / 51 | element 13 |
| 26 | 24.842 | 5.87 | air |  |
| 27 | -27.135 | 1.5 | 1.5906 / 61.9 | element 14 |
| 28 | -86.343 | 3.52 | air |  |
| 29 | 45.811 | 9.72 | 1.5202 / 53.8 | element 15 |
| 30 | -29.816 | 3 | 1.885 / 41 | element 16 |
| 31 | -67.113 | 65.445224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
