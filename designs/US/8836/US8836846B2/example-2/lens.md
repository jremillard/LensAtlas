# Zoom lens, 8 elements, 16.36 to 48.55 mm, f/3.52 to 5.67

- lens: US8836846B2/example-2
- source: US8836846B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.36 to 48.55
- f_number: 3.52 to 5.67
- half_field_deg: 42.64 to 16.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 8 elements
and 8 aspheric surfaces. The focal length is 16.36 to 48.55 mm at f/3.52 to 5.67, with a half field
of 42.64 to 16.28 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 16.36 | 3.52 | 42.64 | 23.622 | 1.5 | 2.699 | 17.873068 |
| 2 | 26 | 4.42 | 28.88 | 10.924 | 2.873 | 5.047 | 20.438984 |
| 3 | 48.55 | 5.67 | 16.28 | 1.5 | 4.306 | 6.838 | 32.589596 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -530.812 | 1.5 | 1.881 / 40.14 | element 1 |
| 2 | 13.312 | 3.75 | air | asphere |
| 3 | 19.154 | 2.064 | 2.00272 / 19.32 | element 2 |
| 4 | 31.732 | d4 | air |  |
| 5 | 12.823 | 2.823 | 1.59201 / 67.02 | element 3, asphere |
| 6 | 139.378 | 1.2 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 9.526 | 3.429 | 1.497 / 81.61 | element 4 |
| 9 | -28.022 | 0.7 | 1.83481 / 42.72 | element 5 |
| 10 | 8.958 | 1.333 | air |  |
| 11 | 10.967 | 2.944 | 1.55332 / 71.68 | element 6, asphere |
| 12 | -19.52 | d12 | air | asphere |
| 13 | 30.112 | 0.8 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 9.588 | d14 | air | asphere |
| 15 | 103.613 | 1.5 | 1.82115 / 24.06 | element 8, asphere |
| 16 | 11462.532 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8981 | 3.36674E-05 | -4.49798E-09 | 4.73252E-10 | -1.86737E-12 |
| 5 | 0 | 8.93507E-06 | 8.16036E-07 | -1.8084E-08 | 4.73973E-10 |
| 6 | 0 | 1.30834E-05 | 1.04173E-06 | -1.69999E-08 | 4.52128E-10 |
| 11 | 0 | -1.81236E-04 | 2.25394E-06 | -2.21213E-08 | 2.75285E-09 |
| 12 | 0 | 1.68672E-05 | 3.00885E-06 | -3.90391E-08 | 3.46239E-09 |
| 13 | 0 | -4.80339E-04 | 1.48179E-05 | -2.16127E-07 | -4.07265E-10 |
| 14 | 0 | -4.97887E-04 | 1.55098E-05 | -3.85762E-07 | 3.09277E-09 |
| 15 | 0 | 3.66421E-05 | 4.5036E-07 | -1.14419E-08 | 1.06259E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.36 | mm | 0.0654 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.55 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
