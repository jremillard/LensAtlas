# Zoom lens, 8 elements, 3.88 to 14.94 mm, f/2.75 to 6.2

- lens: US9429767B2/table-31
- source: US9429767B2
- example: Table 31, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.88 to 14.94
- f_number: 2.75 to 6.2
- half_field_deg: 37.37 to 10.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 8 elements and 6
aspheric surfaces. The focal length is 3.88 to 14.94 mm at f/2.75 to 6.2, with a half field of 37.37
to 10.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 2.75 | 37.37 | 12.233 | 1.586 | 1.059 | 0.368241 |
| 2 | 8.6 | 4.55 | 17.62 | 4.867 | 0.879 | 9.133 | 0.363345 |
| 3 | 14.94 | 6.2 | 10.17 | 0.202 | 4.192 | 10.484 | 0.358637 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.305 | 0.501 | 1.61881 / 63.9 | element 1, asphere |
| 2 | 6.544 | 1.138 | air | asphere |
| 3 | infinity | 5.899 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 23.36 | 1.052 | 1.94594 / 18 | element 2 |
| 6 | 59.916 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 4.916 | 1.543 | 1.497 / 81.6 | element 3, asphere |
| 9 | -10.983 | 0.157 | air | asphere |
| 10 | 7.179 | 1.519 | 1.618 / 63.4 | element 4 |
| 11 | -17.067 | 1.041 | 1.883 / 40.8 | element 5 |
| 12 | 3.74 | 0.478 | air |  |
| 13 | 5.201 | 1.169 | 1.497 / 81.6 | element 6 |
| 14 | 1693.892 | d14 | air |  |
| 15 | -226.424 | 0.548 | 1.435 / 95 | element 7 |
| 16 | 6.961 | d16 | air |  |
| 17 | -42.365 | 1.449 | 1.52538 / 56.3 | element 8, asphere |
| 18 | -5.144 | 0.3 | air | asphere |
| 19 | infinity | 3.9 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.1 | air |  |
| 21 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.07472E-04 | 3.16503E-05 | -4.30001E-07 |
| 2 | 0 | -1.26881E-03 | 3.27667E-05 | 4.26085E-07 |
| 8 | 0 | -8.38272E-04 | -1.24613E-05 | 9.62395E-07 |
| 9 | 0 | 6.00926E-04 | 2.94584E-06 | 1.56968E-06 |
| 17 | 0 | 3.79177E-04 | -5.85431E-05 | -7.33881E-06 |
| 18 | 0 | 3.74928E-03 | -1.50964E-04 | -2.33233E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.37 deg, position 1 | 2.46 | mm | 0.0492 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 8.6 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.62 deg, position 2 | 2.85 | mm | 0.057 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 14.94 | mm | 0.0598 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.00747 | printed | TABLE-US-00031 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.17 deg, position 3 | 2.94 | mm | 0.0588 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_2` (calculated 0.363345), `bf_3` (calculated 0.358637): fB is printed as a
  constant design value for all positions; paraxial focus from the rounded table differs by a few um
  to 0.02 mm.
