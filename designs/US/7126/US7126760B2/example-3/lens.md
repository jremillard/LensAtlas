# Zoom lens, 15 elements, 4.641 to 58.328 mm, f/1.667 to 2.858

- lens: US7126760B2/example-3
- source: US7126760B2
- example: Example 3, table 7 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.641 to 58.328
- f_number: 1.667 to 2.858
- half_field_deg: 34.662 to 2.904
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Image stabilizing zoom
lens". It has 15 elements and 6 aspheric surfaces. The focal length is 4.641 to 58.328 mm at f/1.667
to 2.858, with a half field of 34.662 to 2.904 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.641 | 1.667 | 34.662 | 1 | 35 | 12.4 | 2 | 3.36464 |
| 2 | 26.534 | 2.479 | 6.415 | 28.134 | 7.866 | 8.787 | 5.613 | 3.365398 |
| 3 | 58.328 | 2.858 | 2.904 | 34.5 | 1.5 | 11.345 | 3.055 | 3.365915 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 49.958 | 7.75 | 1.49699 / 81.6 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 71.366 | 4.9 | 1.806 / 40.7 | element 3 |
| 5 | 700 | 0.2 | air |  |
| 6 | 44.149 | 5.3 | 1.83499 / 42.7 | element 4 |
| 7 | 135.024 | d7 | air |  |
| 8 | 135.024 | 1 | 1.83499 / 42.7 | element 5 |
| 9 | 10.141 | 6 | air |  |
| 10 | -21.351 | 1.35 | 1.60602 / 57.4 | element 6, asphere |
| 11 | 21.351 | 1.35 | air | asphere |
| 12 | 26.142 | 3.6 | 1.84665 / 23.8 | element 7 |
| 13 | -26.142 | 1 | 1.83401 / 37.2 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 24.306 | 3 | 1.5145 / 63.1 | element 9, asphere |
| 17 | -24.306 | 0.8 | air | asphere |
| 18 | infinity | 1.05 | 1.80518 / 25.4 | element 10 |
| 19 | 60 | 3.5 | air |  |
| 20 | -23.088 | 1 | 1.6968 / 55.6 | element 11 |
| 21 | 23.088 | 1.8 | 1.84665 / 23.8 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | 28.185 | 3 | 1.48749 / 70.4 | element 13 |
| 24 | -28.185 | 1 | 1.84665 / 23.8 | element 14 |
| 25 | 55.157 | 1 | air |  |
| 26 | 15.058 | 4.5 | 1.5145 / 63.1 | element 15, asphere |
| 27 | -15.058 | d27 | air | asphere |
| 28 | infinity | 20 | 1.58913 / 61.2 | plate |
| 29 | infinity | 3 | 1.51633 / 64.1 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0.183153 | 2.40673E-05 | 6.75939E-08 | -8.81965E-10 |
| 11 | 0.183153 | -2.40673E-05 | -6.75939E-08 | 8.81965E-10 |
| 16 | -0.181885 | -1.41053E-05 | -1.37944E-08 | 0 |
| 17 | -0.181885 | 1.41053E-05 | 1.37944E-08 | 0 |
| 26 | -1.39166 | -3.03277E-05 | 8.13292E-08 | 0 |
| 27 | -1.39166 | 3.03277E-05 | -8.13292E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.641 | mm | 0.0186 | printed | Example 3, table 7 in text.md |
| f_2 | focal length | position 2 | 26.534 | mm | 0.106 | printed | Example 3, table 7 in text.md |
| f_3 | focal length | position 3 | 58.328 | mm | 0.233 | printed | Example 3, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of aspheres names surfaces 23 and 24; the coefficients belong to surfaces 26 and 27, as
  in examples 2, 4 and 5: with them there light on the axis comes together, with the printed numbers
  it misses by millimeters.
- The glasses of surfaces 23 and 26 are printed as 1.49699 / 81.6 and 1.60602 / 57.4, as in example
  1. 1.48749 / 70.4 and 1.51450 / 63.1 are used, the glasses of examples 2, 4 and 5, which have
  nearly the same radii here: with them all three focal lengths fit exactly and the image stays in
  place; as printed the focal lengths are 20 % short.
- The table was read by an AI from the text of the patent and traced before it was taken.
