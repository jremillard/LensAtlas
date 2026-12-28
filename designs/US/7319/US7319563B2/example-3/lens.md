# Zoom lens, 6 elements, 5.96 to 17.34 mm, f/2.89 to 5.11

- lens: US7319563B2/example-3
- source: US7319563B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 17.34
- f_number: 2.89 to 5.11
- half_field_deg: 31.59 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device and camera". It has 6 elements and 5 aspheric surfaces. The focal length is 5.96 to 17.34 mm
at f/2.89 to 5.11, with a half field of 31.59 to 11.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.96 | 2.89 | 31.585 | 16.562 | 3.23 | 3.921 | 0.633799 |
| 2 | 10.05 | 3.57 | 19.075 | 6.242 | 6.729 | 4.102 | 0.632447 |
| 3 | 17.34 | 5.11 | 11.55 | 1.422 | 15.4 | 2.011 | 0.610437 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.5 | 1.5 | 1.80431 / 40.9 | element 1 |
| 2 | 5.807 | 1.5 | air | asphere |
| 3 | 9.487 | 1.8 | 1.84666 / 23.8 | element 2 |
| 4 | 27.52 | d4 | air |  |
| 5 | infinity | 0.9 | air | stop |
| 6 | 5.031 | 2.35 | 1.80431 / 40.9 | element 3, asphere |
| 7 | -5.088 | 0.5 | 1.69895 / 30 | element 4 |
| 8 | 3.876 | 0.9 | 1.60602 / 57.4 | element 5 |
| 9 | 5.41 | d9 | air | asphere |
| 10 | 24.154 | 1.6 | 1.66547 / 55.2 | element 6, asphere |
| 11 | -29.807 | d11 | air | asphere |
| 12 | infinity | 2.04 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.00818 | 2.47026E-04 | 4.7018E-06 | -1.25469E-07 | 1.58935E-09 | 0 | 0 |
| 6 | -0.898118 | 6.71516E-04 | 4.5241E-05 | -9.63004E-06 | 5.83782E-07 | 0 | 0 |
| 9 | 0 | 3.06701E-03 | 3.60221E-04 | -2.91776E-05 | 2.00545E-06 | 0 | 0 |
| 10 | 0 | -3.51348E-04 | 2.95595E-05 | -6.84761E-06 | 6.66102E-07 | -3.56669E-08 | 7.75914E-10 |
| 11 | 0 | -1.06774E-04 | -1.66481E-05 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.34 | mm | 0.0694 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
