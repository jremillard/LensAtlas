# Zoom lens, 8 elements, 39.32 to 149.582 mm, f/6 to 13

- lens: US7006302B2/example-9
- source: US7006302B2
- example: Example 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.32 to 149.582
- f_number: 6 to 13
- half_field_deg: 28.11 to 8.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39.32 to 149.582 mm
at f/6 to 13, with a half field of 28.11 to 8.11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.32 | 6 | 28.11 | 4.38 | 10.19 | 8.39 |
| 2 | 75.541 | 9 | 15.65 | 12.58 | 5.13 | 23.17 |
| 3 | 149.582 | 13 | 8.11 | 17.59 | 1.5 | 52.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.189 | 1.21 | 1.84666 / 23.78 | element 1 |
| 2 | -28.872 | 0.2 | air |  |
| 3 | 19.699 | 3.46 | 1.497 / 81.54 | element 2 |
| 4 | -162.696 | d4 | air |  |
| 5 | infinity | 1.13 | air | stop |
| 6 | -40.586 | 1.03 | 1.84666 / 23.78 | element 3 |
| 7 | 404.938 | 0.87 | air |  |
| 8 | 24.288 | 3.48 | 1.61293 / 37 | element 4 |
| 9 | -5.886 | 1.05 | 1.788 / 47.37 | element 5 |
| 10 | 19.197 | 0.34 | air |  |
| 11 | 19.093 | 4.03 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -9.247 | d12 | air | asphere |
| 13 | -55.427 | 3.31 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -88.668 | 1.98 | air | asphere |
| 15 | -10.996 | 1.5 | 1.741 / 52.64 | element 8 |
| 16 | 174.539 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.16096E-04 | 4.3989E-06 | 0 | 0 |
| 12 | 0 | -5.32787E-06 | 4.60212E-06 | -1.77226E-07 | 5.08633E-09 |
| 13 | 0 | -9.17149E-05 | -1.89922E-06 | 4.63745E-08 | -3.42772E-10 |
| 14 | 0 | -2.22227E-04 | -3.89612E-06 | 5.86071E-08 | -4.01718E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.32 | mm | 0.157 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.11 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 75.541 | mm | 0.302 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.65 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 149.582 | mm | 0.598 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.11 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
