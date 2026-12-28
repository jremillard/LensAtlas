# Zoom lens, 8 elements, 39.3 to 145 mm, f/6.2 to 13.45

- lens: US7006302B2/example-7
- source: US7006302B2
- example: Example 7, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 145
- f_number: 6.2 to 13.45
- half_field_deg: 28 to 8.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image-formation lens,system and imaging system
using the same". It has 8 elements and 4 aspheric surfaces. The focal length is 39.3 to 145 mm at
f/6.2 to 13.45, with a half field of 28 to 8.36 degrees. The table gives 3 positions.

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
| 1 | 39.3 | 6.2 | 28 | 5 | 9.68 | 8.53 |
| 2 | 75.5 | 9.1 | 15.58 | 11.3 | 4.98 | 24.65 |
| 3 | 145 | 13.45 | 8.36 | 17.23 | 1.2 | 51.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.48 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -24.497 | 0.2 | air |  |
| 3 | 22.917 | 4.04 | 1.497 / 81.54 | element 2 |
| 4 | -49.504 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | -23.414 | 1 | 1.8061 / 40.92 | element 3 |
| 7 | 7.144 | 2.18 | 1.62004 / 36.26 | element 4 |
| 8 | -45.233 | 0.5 | air |  |
| 9 | 10.841 | 2.5 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 26.817 | 1.52 | air | asphere |
| 11 | -42.009 | 3.09 | 1.54072 / 47.23 | element 6 |
| 12 | -10.509 | d12 | air |  |
| 13 | -23.667 | 2.5 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -27.641 | 2.5 | air | asphere |
| 15 | -10.189 | 1.5 | 1.788 / 47.37 | element 8 |
| 16 | -167.91 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 3.38358E-04 | 2.38063E-06 | -4.04123E-08 | 6.37361E-09 |
| 10 | 0 | 5.61368E-04 | 6.64717E-06 | -2.28781E-07 | 1.53151E-08 |
| 13 | -3.341 | -9.45199E-06 | -1.85763E-06 | 3.83692E-08 | -8.96675E-11 |
| 14 | 0 | -1.2783E-04 | -2.88552E-06 | 2.81282E-08 | -7.02507E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.0 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.58 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.36 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
