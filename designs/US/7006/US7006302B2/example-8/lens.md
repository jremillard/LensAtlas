# Zoom lens, 9 elements, 39.283 to 144.797 mm, f/6 to 13

- lens: US7006302B2/example-8
- source: US7006302B2
- example: Example 8, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.283 to 144.797
- f_number: 6 to 13
- half_field_deg: 28.02 to 8.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 9 elements and 4 aspheric surfaces. The focal length is 39.283 to 144.797 mm
at f/6 to 13, with a half field of 28.02 to 8.36 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.283 | 6 | 28.02 | 4.38 | 10.51 | 7.7 |
| 2 | 75.456 | 8.8 | 15.52 | 12.03 | 5.26 | 22.73 |
| 3 | 144.797 | 13 | 8.36 | 17.3 | 1.5 | 49.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.112 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -28.788 | 0.2 | air |  |
| 3 | 20.896 | 3.69 | 1.497 / 81.54 | element 2 |
| 4 | -114.716 | d4 | air |  |
| 5 | infinity | 1.26 | air | stop |
| 6 | -22.657 | 1 | 1.8061 / 40.92 | element 3 |
| 7 | 16.08 | 1.83 | 1.56384 / 60.67 | element 4 |
| 8 | -75.029 | 0.3 | air |  |
| 9 | 17.476 | 4.62 | 1.58144 / 40.75 | element 5 |
| 10 | -6.979 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | -28.094 | 0.3 | air |  |
| 12 | -51.912 | 2 | 1.58313 / 59.38 | element 7, asphere |
| 13 | -13.146 | d13 | air | asphere |
| 14 | -126.065 | 3.32 | 1.52542 / 55.78 | element 8, asphere |
| 15 | -635.196 | 2.84 | air | asphere |
| 16 | -11 | 1.5 | 1.7725 / 49.6 | element 9 |
| 17 | 758.499 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 1.56036E-04 | 9.55751E-06 | 1.90051E-07 | -2.51432E-13 |
| 13 | 0 | 1.73456E-04 | 1.05058E-05 | -1.61415E-08 | 7.62286E-09 |
| 14 | 0 | -9.31141E-05 | -1.96883E-06 | 3.73479E-08 | -1.41308E-10 |
| 15 | 0 | -2.24116E-04 | -2.79833E-06 | 3.35837E-08 | -1.77883E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.283 | mm | 0.157 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.02 deg, position 1 | 21.633 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 75.456 | mm | 0.302 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.52 deg, position 2 | 21.633 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 144.797 | mm | 0.579 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.36 deg, position 3 | 21.633 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
