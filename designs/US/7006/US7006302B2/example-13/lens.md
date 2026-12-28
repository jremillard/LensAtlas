# Zoom lens, 7 elements, 7.949 to 23.849 mm, f/3.31 to 4.45

- lens: US7006302B2/example-13
- source: US7006302B2
- example: Example 13, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.949 to 23.849
- f_number: 3.31 to 4.45
- half_field_deg: 30.32 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 7 elements and 4 aspheric surfaces. The focal length is 7.949 to 23.849 mm
at f/3.31 to 4.45, with a half field of 30.32 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 7.949 | 3.31 | 30.32 | 19.52 | 3.22 | 3.83 |
| 2 | 15 | 3.59 | 16.59 | 6.94 | 9.33 | 4 |
| 3 | 23.849 | 4.45 | 10.5 | 2.2 | 18.17 | 2.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.196 | 1.2 | 1.72647 / 54.94 | element 1 |
| 2 | 7.9 | 3.23 | air |  |
| 3 | 32.21 | 2.4 | 1.847 / 24 | element 2, asphere |
| 4 | 345.667 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 9.306 | 2 | 1.77902 / 48.33 | element 3, asphere |
| 7 | 207.814 | 0.1 | air | asphere |
| 8 | 15.087 | 2.4 | 1.79437 / 42.61 | element 4 |
| 9 | -9.822 | 2.91 | 1.72737 / 28.16 | element 5 |
| 10 | 4.71 | 1.3 | air |  |
| 11 | 8.637 | 1.5 | 1.7988 / 39.86 | element 6 |
| 12 | 12.918 | d12 | air |  |
| 13 | 41.673 | 2 | 1.80825 / 35.09 | element 7 |
| 14 | -64.206 | d14 | air |  |
| 15 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -13.992 | -3.65766E-05 | 2.62458E-07 | 3.33132E-08 | 2.43049E-09 |
| 4 | 3089.485 | -1.96439E-04 | -2.86122E-06 | 1.6372E-07 | 5.06912E-10 |
| 6 | -0.131 | 3.45366E-05 | -3.02117E-06 | 0 | 0 |
| 7 | 0 | 1.96643E-04 | -2.38883E-06 | -3.81744E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.949 | mm | 0.0318 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.32 deg, position 1 | 4.44 | mm | 0.0888 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.59 deg, position 2 | 4.44 | mm | 0.0888 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 23.849 | mm | 0.0954 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.5 deg, position 3 | 4.44 | mm | 0.0888 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
