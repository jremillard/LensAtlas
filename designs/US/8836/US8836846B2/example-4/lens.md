# Zoom lens, 11 elements, 16.49 to 48.51 mm, f/3.61 to 5.77

- lens: US8836846B2/example-4
- source: US8836846B2
- example: Numerical Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.49 to 48.51
- f_number: 3.61 to 5.77
- half_field_deg: 42.25 to 16.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 6 aspheric surfaces. The focal length is 16.49 to 48.51 mm at f/3.61 to 5.77, with a
half field of 42.25 to 16.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.49 | 3.61 | 42.25 | 23.786 | 3.781 | 2.827 | 13.028699 |
| 2 | 28.2 | 4.76 | 26.87 | 10.034 | 5.381 | 5.203 | 17.946161 |
| 3 | 48.51 | 5.77 | 16.15 | 0.8 | 9.053 | 6.405 | 25.980942 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.531 | 1.2 | 1.881 / 40.14 | element 1 |
| 2 | 13.181 | 0.15 | 1.5342 / 41.73 | element 2 |
| 3 | 12.128 | 4.672 | air | asphere |
| 4 | 18.837 | 1.798 | 2.00272 / 19.32 | element 3 |
| 5 | 28 | d5 | air |  |
| 6 | 12.028 | 3.017 | 1.59201 / 67.02 | element 4, asphere |
| 7 | -2615.434 | 1 | air | asphere |
| 8 | infinity | 0.3 | air | stop |
| 9 | 9.715 | 3.818 | 1.497 / 81.61 | element 5 |
| 10 | -23.551 | 0.7 | 1.83481 / 42.72 | element 6 |
| 11 | 8.082 | 1.459 | air |  |
| 12 | 15.626 | 2.5 | 1.48749 / 70.45 | element 7 |
| 13 | -25.435 | 0.5 | air |  |
| 14 | 29.897 | 1.142 | 1.48749 / 70.45 | element 8 |
| 15 | 253.09 | d15 | air |  |
| 16 | -24.028 | 0.8 | 1.76802 / 49.24 | element 9, asphere |
| 17 | 56.9 | d17 | air | asphere |
| 18 | 563.46 | 0.15 | 1.5342 / 41.73 | element 10, asphere |
| 19 | 311.523 | 1.7 | 1.834 / 37.34 | element 11 |
| 20 | -48.085 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0568546 | -1.90925E-05 | -3.67341E-07 | 2.217E-09 | -2.45637E-11 |
| 6 | 0 | -3.84963E-06 | -2.05025E-07 | 4.04368E-09 | -1.14032E-10 |
| 7 | 0 | 1.39413E-05 | -9.38047E-08 | -1.17526E-09 | -6.38308E-11 |
| 16 | 0 | -2.25879E-04 | 2.11221E-05 | -6.03816E-07 | 6.85603E-09 |
| 17 | 0 | -1.5211E-04 | 1.71789E-05 | -4.68628E-07 | 4.78057E-09 |
| 18 | -2 | 4.21186E-06 | 3.59219E-07 | -4.4948E-09 | 2.02715E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.49 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 48.51 | mm | 0.194 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
