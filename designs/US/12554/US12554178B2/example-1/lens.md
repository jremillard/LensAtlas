# Telephoto lens, 18 elements, 179.88 mm, f/3.6

- lens: US12554178B2/example-1
- source: US12554178B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 179.88
- f_number: 3.6
- half_field_deg: 6.86
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 18 elements and 6 aspheric surfaces. The focal length is 179.88 mm at f/3.6, with a
half field of 6.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.719 | 4.93 | 1.48749 / 70.2 | element 1 |
| 2 | -267.02 | 2 | air |  |
| 3 | 80.513 | 4.62 | 1.49684 / 81.7 | element 2 |
| 4 | 285.557 | 5.29 | air |  |
| 5 | 50.471 | 7.23 | 1.49629 / 82 | element 3 |
| 6 | -511.388 | 1.93 | 1.70967 / 56.3 | element 4 |
| 7 | 41.048 | 45.15 | air |  |
| 8 | 41.7 | 4.87 | 1.49619 / 82 | element 5 |
| 9 | -6326.86 | 0.2 | air |  |
| 10 | 68.544 | 1.42 | 1.77124 / 50.5 | element 6 |
| 11 | 27.709 | 5.2 | 1.49599 / 82.1 | element 7 |
| 12 | -888.343 | 2.82 | air |  |
| 13 | infinity | 3.31 | air | stop |
| 14 | -119.115 | 1.72 | 1.81505 / 46.8 | element 8 |
| 15 | 44.102 | 2.36 | air |  |
| 16 | -85.452 | 1.75 | 1.81509 / 46.8 | element 9 |
| 17 | 54.42 | 3.23 | 1.90264 / 19.5 | element 10 |
| 18 | -416.345 | 11.4 | air |  |
| 19 | 112.731 | 1.87 | 1.9233 / 18.9 | element 11 |
| 20 | 54.385 | 1.96 | air |  |
| 21 | 61.745 | 6.27 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -38.905 | 1.91 | air | asphere |
| 23 | 47.66 | 8.2 | 1.497 / 81.5 | element 13, asphere |
| 24 | -37.336 | 1.72 | air | asphere |
| 25 | -139.574 | 1.88 | 1.58313 / 59.4 | element 14, asphere |
| 26 | 29.777 | 6.85 | air | asphere |
| 27 | -88.136 | 4.55 | 1.72165 / 44.2 | element 15 |
| 28 | -28.483 | 1.98 | 1.49652 / 82 | element 16 |
| 29 | 81.833 | 16.86 | air |  |
| 30 | -67.083 | 1.99 | 1.59885 / 67.4 | element 17 |
| 31 | 271.152 | 0.18 | air |  |
| 32 | 37.993 | 5.43 | 1.49939 / 76.3 | element 18 |
| 33 | 112.075 | 27.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -3.48002E-06 | -6.5624E-09 | 4.08341E-11 | -5.5583E-14 |
| 22 | 0 | 6.17521E-06 | -4.89932E-09 | 1.54432E-11 | -9.57953E-15 |
| 23 | 0 | 2.09252E-06 | -6.35516E-10 | 1.32715E-12 | 2.01394E-15 |
| 24 | 0 | 5.96878E-06 | -2.65107E-09 | 7.36761E-12 | -3.82552E-15 |
| 25 | 0 | 1.9606E-05 | -7.08573E-08 | 1.51309E-10 | -1.46756E-13 |
| 26 | 0 | 1.78945E-05 | -5.37049E-08 | 7.12464E-11 | 7.47341E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 179.88 | mm | 0.72 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 27.03 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.86 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
