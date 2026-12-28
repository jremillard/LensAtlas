# Zoom lens, 8 elements, 16.32 to 48.5 mm, f/3.52 to 5.67

- lens: US8836846B2/example-1
- source: US8836846B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.32 to 48.5
- f_number: 3.52 to 5.67
- half_field_deg: 43 to 16.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 8 elements
and 7 aspheric surfaces. The focal length is 16.32 to 48.5 mm at f/3.52 to 5.67, with a half field
of 43 to 16.11 degrees. The table gives 3 positions.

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
| 1 | 16.32 | 3.52 | 43 | 23.669 | 2.183 | 5.104 | 13.541496 |
| 2 | 26 | 4.42 | 28.95 | 11.859 | 2.932 | 6.012 | 19.389078 |
| 3 | 48.5 | 5.67 | 16.11 | 1.5 | 6.339 | 6.104 | 30.200714 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.893 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 12.257 | 4.42 | air | asphere |
| 3 | 18.713 | 2.09 | 2.00272 / 19.32 | element 2 |
| 4 | 29 | d4 | air |  |
| 5 | 12.777 | 3.281 | 1.59201 / 67.02 | element 3, asphere |
| 6 | -510.73 | 1 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 9.006 | 3.935 | 1.497 / 81.61 | element 4 |
| 9 | -18.926 | 0.7 | 1.83481 / 42.72 | element 5 |
| 10 | 8.26 | 1.5 | air |  |
| 11 | 13.209 | 2.316 | 1.59201 / 67.02 | element 6, asphere |
| 12 | -32.001 | d12 | air | asphere |
| 13 | 32.238 | 0.973 | 1.8208 / 42.71 | element 7, asphere |
| 14 | 13.025 | d14 | air | asphere |
| 15 | 34.789 | 1.527 | 1.84666 / 23.78 | element 8 |
| 16 | 68 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.857599 | 3.97783E-05 | 1.08336E-07 | 3.50438E-10 | -6.55727E-13 |
| 5 | 0 | 3.89427E-06 | 6.45337E-07 | -1.21633E-08 | 1.67533E-10 |
| 6 | 0 | 1.10029E-06 | 6.40251E-07 | -1.53082E-08 | 1.70075E-10 |
| 11 | 0 | -2.78833E-05 | 3.72244E-06 | 1.0069E-08 | 3.24767E-09 |
| 12 | 0 | 4.26809E-05 | 5.96646E-06 | -6.40728E-08 | 5.51498E-09 |
| 13 | 0 | -7.54072E-04 | 2.20995E-05 | -3.3469E-07 | 1.06944E-09 |
| 14 | 0 | -7.98042E-04 | 2.30095E-05 | -4.05698E-07 | 2.27119E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.32 | mm | 0.0653 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
