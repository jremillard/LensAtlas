# Zoom lens, 6 elements, 5.1 to 21.93 mm, f/2.59 to 5.96

- lens: US7978420B2/embodiment-2
- source: US7978420B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 21.93
- f_number: 2.59 to 5.96
- half_field_deg: 38.85 to 9.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 5.1 to 21.93 mm at f/2.59 to 5.96, with a half field of
38.85 to 9.76 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.59 | 38.85 | 16.63 | 4.6 | 2.999 | 0.028552 |
| 2 | 10.58 | 3.64 | 19.97 | 5.672 | 10.211 | 3.109 | -0.011615 |
| 3 | 21.93 | 5.96 | 9.76 | 0.88 | 22.308 | 1.9 | -0.005983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.861 | 0.856 | 1.83441 / 37.29 | element 1, asphere |
| 2 | 6.216 | 1.44 | air | asphere |
| 3 | 11.5062 | 1.676 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 27.5092 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 6.066 | 1.599 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -18.57 | 0.1 | air | asphere |
| 8 | 20.914 | 1.508 | 1.8484 / 42.34 | element 4 |
| 9 | -5.878 | 0.4 | 1.68893 / 31.16 | element 5 |
| 10 | 4.322 | d10 | air | asphere |
| 11 | 38.25 | 1.614 | 1.58313 / 59.46 | element 6 |
| 12 | -14.779 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20 | -5.771E-04 | 2.1678E-05 | -3.6784E-07 | 2.2661E-09 |
| 2 | -0.63006 | -3.6169E-04 | -4.5452E-06 | 9.5439E-07 | -1.9289E-08 |
| 3 | 0.58272 | 1.8111E-04 | -1.6609E-05 | 6.0704E-07 | -7.797E-09 |
| 6 | 0.74255 | -1.464E-03 | -7.7795E-05 | -1.3862E-06 | -1.2258E-06 |
| 7 | -18.912 | -3.2424E-04 | -5.7153E-05 | -6.6201E-06 | -4.426E-07 |
| 10 | 0 | 2.0465E-04 | 8.23E-05 | 0 | 0 |
| 12 | 4.1053 | 7.1804E-04 | -2.0675E-05 | 7.962E-07 | -1.0518E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.58 | mm | 0.0423 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.93 | mm | 0.0877 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
