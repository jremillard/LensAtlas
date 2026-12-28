# Zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.76

- lens: US9429767B2/table-16
- source: US9429767B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 19.6
- f_number: 2.48 to 5.76
- half_field_deg: 37.36 to 8.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 10 elements and 10
aspheric surfaces. The focal length is 4.1 to 19.6 mm at f/2.48 to 5.76, with a half field of 37.36
to 8.91 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.48 | 37.36 | 14.081 | 1.659 | 1.5 | 0.370955 |
| 2 | 8.96 | 3.96 | 19.07 | 6.907 | 2.024 | 8.308 | 0.376201 |
| 3 | 19.6 | 5.76 | 8.91 | 0.298 | 12.581 | 4.362 | 0.374465 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 497.893 | 0.4 | 1.62263 / 58.2 | element 1, asphere |
| 2 | 4.978 | 1.9 | air | asphere |
| 3 | infinity | 4 | 2.001 / 29.1 |  |
| 4 | infinity | -0.018 | air |  |
| 5 | 38.486 | 1.088 | 1.94594 / 18 | element 2 |
| 6 | -25.277 | 0.35 | air |  |
| 7 | -14.534 | 0.6 | 1.88202 / 37.2 | element 3, asphere |
| 8 | 95.981 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.567 | 1.967 | 1.55332 / 71.7 | element 4, asphere |
| 11 | -16.13 | 0.167 | air | asphere |
| 12 | 9.737 | 1.359 | 1.497 / 81.6 | element 5 |
| 13 | -69.346 | 0.762 | 1.91082 / 35.3 | element 6 |
| 14 | 5.105 | 0.618 | air |  |
| 15 | 8.456 | 1.428 | 1.59349 / 67 | element 7 |
| 16 | -12.579 | d16 | air |  |
| 17 | -11.55 | 0.636 | 1.92286 / 20.9 | element 8 |
| 18 | -7.904 | 0.727 | air |  |
| 19 | -10.757 | 0.5 | 1.80139 / 45.5 | element 9, asphere |
| 20 | 20.576 | d20 | air | asphere |
| 21 | -499.34 | 1.526 | 1.54358 / 55.7 | element 10, asphere |
| 22 | -10.652 | 0.87 | air | asphere |
| 23 | infinity | 4.6 | 1.7725 / 49.6 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.09595E-03 | 4.96628E-05 | -2.57715E-07 | -1.19594E-08 |
| 2 | -0.0698 | -1.32086E-03 | 1.33655E-05 | 6.99625E-07 | 1.33896E-07 |
| 7 | 0 | 9.91934E-05 | -1.0002E-05 | -3.59431E-07 | 1.74622E-07 |
| 8 | 0 | -1.30697E-04 | -1.63717E-05 | 1.08982E-06 | 4.39031E-08 |
| 10 | -3.3623 | 1.85333E-03 | -6.58959E-05 | 3.52759E-06 | -1.25428E-07 |
| 11 | 0 | 5.28876E-04 | -1.27476E-05 | 1.32819E-06 | -8.61335E-08 |
| 19 | 0 | -8.65399E-04 | -5.80561E-05 | 2.49987E-05 | -2.26402E-06 |
| 20 | 0 | -5.5453E-04 | -3.316E-05 | 2.02614E-05 | -1.86428E-06 |
| 21 | 0 | 5.2443E-04 | -3.19902E-04 | 1.90131E-05 | -9.37217E-07 |
| 22 | 0 | 8.45259E-04 | -3.06099E-04 | 1.49379E-05 | -5.42697E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.36 deg, position 1 | 2.54 | mm | 0.0508 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.07 deg, position 2 | 2.97 | mm | 0.0594 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0098 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.91 deg, position 3 | 3.08 | mm | 0.0616 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.376201): fB is printed as a constant design value for all
  positions; paraxial focus from the rounded table differs by a few um to 0.02 mm.
