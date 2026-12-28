# Zoom lens, 11 elements, 6.24 to 29.89 mm, f/1.75 to 2.84

- lens: US8873155B2/example-1
- source: US8873155B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.24 to 29.89
- f_number: 1.75 to 2.84
- half_field_deg: 37.26 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 3 aspheric surfaces. The focal length is 6.24 to 29.89 mm at
f/1.75 to 2.84, with a half field of 37.26 to 8.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.24 | 1.75 | 37.26 | 0.29 | 19.29 | 3.68 | 5.82 |
| 2 | 13.68 | 2.16 | 19.25 | 8.61 | 6.77 | 4.67 | 8.9 |
| 3 | 29.89 | 2.84 | 8.79 | 17.34 | 2.5 | 15.87 | 6.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.017 | 1.2 | 1.95906 / 17.5 | element 1 |
| 2 | 18.42 | 5.11 | 1.83481 / 42.7 | element 2 |
| 3 | 63.744 | d3 | air |  |
| 4 | 31.426 | 0.9 | 1.883 / 40.8 | element 3 |
| 5 | 7.979 | 5.44 | air |  |
| 6 | -35.773 | 0.7 | 1.713 / 53.9 | element 4 |
| 7 | 21.04 | 0.89 | air |  |
| 8 | 16.642 | 1.74 | 2.00272 / 19.3 | element 5 |
| 9 | 40.798 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 11.21 | 3.05 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -24.997 | 0.2 | air | asphere |
| 13 | 13.695 | 2.25 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -68.097 | 0.6 | 1.69895 / 30.1 | element 8 |
| 15 | 7.74 | 1.99 | air |  |
| 16 | -12.068 | 1.25 | 1.59522 / 67.7 | element 9 |
| 17 | -8.906 | d17 | air |  |
| 18 | 17.981 | 3.06 | 1.91082 / 35.3 | element 10 |
| 19 | -21.166 | 0.6 | 1.92286 / 18.9 | element 11 |
| 20 | 61.333 | d20 | air |  |
| 21 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.426209 | -2.04663E-04 | -2.18028E-06 | -7.37121E-08 | 2.71327E-09 |
| 12 | 0 | 8.02434E-05 | -3.85411E-06 | 1.39289E-07 | 0 |
| 13 | -0.12346 | 4.96525E-05 | -6.32488E-08 | 1.8414E-07 | 1.61498E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.24 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.15 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.26 deg, position 1 | 4.28 | mm | 0.0856 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 13.68 | mm | 0.0547 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.22 | mm | 0.0409 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.89 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.06 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
