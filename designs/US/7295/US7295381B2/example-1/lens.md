# Zoom lens, 7 elements, 5.66 to 21.51 mm, f/3.18 to 5.97

- lens: US7295381B2/example-1
- source: US7295381B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.66 to 21.51
- f_number: 3.18 to 5.97
- half_field_deg: 27.8 to 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements with spherical surfaces only. The focal length is 5.66 to 21.51 mm at
f/3.18 to 5.97, with a half field of 27.8 to 7.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.66 | 3.18 | 27.8 | 20.87 | 3.95 | 3.96 |
| 2 | 21.51 | 5.97 | 7.9 | 2.49 | 22.67 | 3.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.404 | 0.7 | 1.638539 / 55.4 | element 1 |
| 2 | 7.053 | 0.65 | air |  |
| 3 | 7.505 | 1.8 | 1.84666 / 23.9 | element 2 |
| 4 | 11.801 | d4 | air |  |
| 5 | infinity | 0.44 | air | stop |
| 6 | 27.092 | 1.4 | 1.834 / 37.2 | element 3 |
| 7 | -62.667 | 0.1 | air |  |
| 8 | 6.296 | 2.15 | 1.701536 / 41.2 | element 4 |
| 9 | -13.179 | 2 | 1.805181 / 25.4 | element 5 |
| 10 | 4.967 | 2.96 | air |  |
| 11 | 12.8 | 1.2 | 1.834807 / 42.7 | element 6 |
| 12 | -2062.312 | d12 | air |  |
| 13 | 16.42 | 1.5 | 1.51633 / 64.1 | element 7 |
| 14 | -54.239 | d14 | air |  |
| 15 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.503833 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.66 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 21.51 | mm | 0.086 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- The f=13.57 position is left out because its F-number is not printed.
