# Zoom lens, 12 elements, 14.3 to 41.16 mm, f/3.57 to 6.04

- lens: US8320052B2/example-1
- source: US8320052B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.3 to 41.16
- f_number: 3.57 to 6.04
- half_field_deg: 39.35 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and image pick up
apparatus using the same". It has 12 elements and 5 aspheric surfaces. The focal length is 14.3 to
41.16 mm at f/3.57 to 6.04, with a half field of 39.35 to 15.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 14.3 | 3.57 | 39.35 | 30.45 | 2.43 | 4.23 |
| 2 | 24.21 | 4.59 | 25.3 | 15.3 | 1.74 | 20.15 |
| 3 | 41.16 | 6.04 | 15.155 | 1 | 14.63 | 21.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.314 | 1.85 | 1.7725 / 49.6 | element 1 |
| 2 | 22.006 | 3.47 | air |  |
| 3 | 95.404 | 2 | 1.58313 / 59.38 | element 2 |
| 4 | 14.459 | 8.64 | air | asphere |
| 5 | 27.266 | 2.5 | 1.84666 / 23.78 | element 3 |
| 6 | 49.21 | d6 | air |  |
| 7 | 55.298 | 4.58 | 1.883 / 40.76 | element 4 |
| 8 | -61.934 | 1.6 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 11.837 | 4 | 1.497 / 81.54 | element 5, asphere |
| 11 | -133.102 | 1 | 1.91082 / 35.25 | element 6 |
| 12 | 20.401 | 3.57 | air |  |
| 13 | -120.123 | 1 | 1.5927 / 35.31 | element 7 |
| 14 | 14.62 | 0.4 | air |  |
| 15 | 10.841 | 4 | 1.51742 / 52.43 | element 8 |
| 16 | 14.806 | 0.58 | air |  |
| 17 | 14.11 | 5.66 | 1.497 / 81.61 | element 9, asphere |
| 18 | -55.308 | d18 | air | asphere |
| 19 | 159.991 | 1 | 1.834 / 37.16 | element 10 |
| 20 | 24.088 | 0.8 | 1.63387 / 23.38 | element 11 |
| 21 | 47.331 | d21 | air | asphere |
| 22 | -199.505 | 2.9 | 1.7859 / 44.2 | element 12 |
| 23 | -37.085 | 10 | air |  |
| 24 | infinity | 4.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.538 | -7.1E-07 | -1.78954E-07 | 2.57361E-09 | -1.81715E-11 | 4.84106E-14 |
| 10 | -0.208 | 2.97944E-05 | 2.1246E-07 | 1.03585E-09 | 5.07425E-11 | 0 |
| 17 | -2.601 | -3.24893E-05 | -8.37425E-07 | -3.47475E-08 | 6.59903E-12 | 0 |
| 18 | 9.138 | 5.12618E-05 | 2.35069E-07 | -3.1087E-08 | 2.70639E-10 | 0 |
| 21 | 0 | 6.27939E-06 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24.21 | mm | 0.0968 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 41.16 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
