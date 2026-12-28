# Zoom lens, 5 elements, 4 to 27.2 mm, f/3.6 to 6.6

- lens: US8670184B2/table-9
- source: US8670184B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 27.2
- f_number: 3.6 to 6.6
- half_field_deg: 44.7 to 8.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4 to 27.2
mm at f/3.6 to 6.6, with a half field of 44.7 to 8.1 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 3.6 | 44.7 | 19.728 | 3.124 | 3.484 | 0.593303 |
| 2 | 11.99 | 6.3 | 17.8 | 4.665 | 13.282 | 3.576 | 0.591573 |
| 3 | 27.2 | 6.6 | 8.1 | 0.732 | 32.446 | 2.386 | 0.611077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.234 | 0.6 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 6.158 | 2.401 | air | asphere |
| 3 | 10.569 | 1.922 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 26.762 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.51 | 2.363 | 1.4971 / 81.6 | element 3, asphere |
| 7 | -13.613 | 0.05 | air | asphere |
| 8 | 7.409 | 2.163 | 1.6415 / 19 | element 4, asphere |
| 9 | 3.729 | d9 | air | asphere |
| 10 | 34.624 | 1.9 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -17.072 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.56 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.253E-04 | -8.144E-06 | 3.888E-08 | 0 |
| 2 | 0 | -1.568E-04 | 1.473E-05 | 6.298E-07 | -3.613E-08 |
| 3 | 0 | -7.426E-04 | 5.422E-06 | 1.027E-06 | -2.746E-08 |
| 4 | 0 | -6.045E-04 | 3.726E-07 | 5.781E-07 | -1.744E-08 |
| 6 | -4.281 | 2.505E-03 | -7.799E-05 | 1.04E-06 | 0 |
| 7 | 0 | 1.134E-03 | -8.692E-05 | 2.121E-06 | 0 |
| 8 | 0 | 1.193E-04 | -1.145E-05 | -5.056E-06 | 2.107E-07 |
| 9 | 0 | -1.005E-03 | 3.157E-04 | -5.162E-05 | 2.334E-06 |
| 10 | 0 | 6.925E-04 | -2.286E-05 | 1.024E-06 | -1.289E-08 |
| 11 | 0 | 1.052E-03 | -3.954E-05 | 1.635E-06 | -2.319E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.7 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11.99 | mm | 0.048 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.8 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 27.2 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0136 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.1 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 0.611077): printed fB 0.59, the table gives a paraxial focus
  of 0.611.
