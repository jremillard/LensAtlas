# Zoom lens, 11 elements, 4.667 to 89.839 mm, f/2.92 to 4.75

- lens: US8064144B2/table-10
- source: US8064144B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.667 to 89.839
- f_number: 2.92 to 4.75
- half_field_deg: 39.04 to 2.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 3 aspheric surfaces. The focal length is 4.667 to 89.839 mm at f/2.92 to
4.75, with a half field of 39.04 to 2.29 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6667 | 2.91703 | 39.042 | 0.6 | 28.5134 | 5.0635 | 6.731 | 0.880783 |
| 2 | 30.0051 | 3.53914 | 6.9132 | 24.2513 | 4.2216 | 2.2496 | 13.0677 | 0.878662 |
| 3 | 89.839 | 4.75267 | 2.2857 | 32.4604 | 2.188 | 20.6447 | 3.4617 | 0.906027 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.82438 | 1.15 | 2.2 / 24 | element 1 |
| 2 | 31.02039 | 5.279 | 1.497 / 81.6 | element 2 |
| 3 | 658.4495 | 0.15 | air |  |
| 4 | 28.52422 | 3.6159 | 1.75034 / 48.7 | element 3 |
| 5 | 68.4896 | d5 | air |  |
| 6 | 29.56473 | 0.7 | 2 / 40 | element 4 |
| 7 | 8.61895 | 3.9087 | air |  |
| 8 | -51.68615 | 0.8 | 2 / 40 | element 5 |
| 9 | 11.64585 | 1.1186 | air |  |
| 10 | 14.4052 | 1.9973 | 1.99537 / 20.7 | element 6, asphere |
| 11 | 499.61576 | 0.3 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 8.59978 | 1.7489 | 1.74441 / 49.9 | element 7 |
| 15 | 227.60274 | 0.7949 | air |  |
| 16 | 10.68361 | 2.2013 | 1.7672 / 46 | element 8, asphere |
| 17 | -8.54791 | 0.5274 | 1.80467 / 31.9 | element 9 |
| 18 | 5.91886 | d18 | air |  |
| 19 | 13.4702 | 2.5 | 1.49264 / 69.8 | element 10, asphere |
| 20 | -13.34321 | 0.45 | 1.8385 / 24 | element 11 |
| 21 | -19.19175 | d21 | air |  |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.26403E-05 | -3.24464E-07 | 5.16296E-09 | -7.88014E-11 |
| 16 | 0 | -2.12912E-04 | -1.22648E-06 | -2.48503E-07 | 6.2035E-09 |
| 19 | 0 | -8.34287E-05 | 2.95627E-06 | -6.11855E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6667 | mm | 0.0187 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8809 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.042 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 30.0051 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87889 | mm | 0.015 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 89.839 | mm | 0.359 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.90694 | mm | 0.0449 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
