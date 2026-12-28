# Zoom lens, 14 elements, 12.249 to 97.922 mm, f/4.08

- lens: US10585267B2/example-4
- source: US10585267B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.249 to 97.922
- f_number: 4.08
- half_field_deg: 41.85 to 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 9 aspheric surfaces. The focal length is 12.249 to 97.922 mm at
f/4.08, with a half field of 41.85 to 6.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.249 | 4.08 | 41.85 | 0.7 | 3.815 | 22.349 | 9.28 | 1.292 | 6.483 |
| 2 | 34.004 | 4.082 | 17.2 | 15.816 | 4.95 | 6.671 | 5.196 | 8.37 | 18.065 |
| 3 | 97.922 | 4.084 | 6.15 | 46.062 | 6.457 | 2.303 | 1.3 | 13.696 | 24.123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.849 | 1.8 | 2.001 / 29.13 | element 1 |
| 2 | 52.305 | 7.499 | 1.497 / 81.61 | element 2 |
| 3 | 337.705 | 0.102 | air |  |
| 4 | 56.921 | 5.623 | 1.497 / 81.61 | element 3 |
| 5 | 270.058 | d5 | air |  |
| 6 | 208.403 | 1.2 | 1.80139 / 45.45 | element 4, asphere |
| 7 | 12.544 | 6.999 | air | asphere |
| 8 | -33.599 | 2.525 | 1.6968 / 55.53 | element 5 |
| 9 | 204.269 | 0.549 | air |  |
| 10 | 49.092 | 3.257 | 1.85478 / 24.8 | element 6 |
| 11 | -42.758 | d11 | air |  |
| 12 | -21.692 | 0.9 | 1.497 / 81.61 | element 7, asphere |
| 13 | 627.847 | d13 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 18.377 | 6 | 1.61881 / 63.85 | element 8, asphere |
| 16 | -49.156 | 0.1 | air | asphere |
| 17 | 32.586 | 4.5 | 1.497 / 81.61 | element 9 |
| 18 | -66.83 | 0.204 | air |  |
| 19 | 217.302 | 0.85 | 1.91082 / 35.25 | element 10 |
| 20 | 11.853 | 6.776 | 1.497 / 81.61 | element 11 |
| 21 | -36.983 | d21 | air |  |
| 22 | 98.423 | 1.47 | 1.80139 / 45.45 | element 12, asphere |
| 23 | 12.622 | 2.1 | 1.8081 / 22.76 | element 13 |
| 24 | 18.087 | d24 | air |  |
| 25 | 50.528 | 5.026 | 1.497 / 81.61 | element 14, asphere |
| 26 | -39.494 | 15.485 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.3424E-05 | 5.6771E-08 | 7.7876E-11 | -8.1659E-13 | 1.2937E-15 |
| 7 | 0 | -4.25E-05 | -2.3025E-08 | -2.8838E-09 | 2.688E-11 | -1.2108E-13 |
| 12 | 0 | -9.5001E-06 | 2.2724E-08 | -5.3995E-11 | 2.5919E-11 | -1.7301E-13 |
| 13 | 0 | -1.5697E-05 | 4.7395E-09 | 1.1966E-09 | -1.1649E-12 | -3.5465E-14 |
| 15 | 0 | -2.5991E-05 | 2.342E-08 | 2.2631E-12 | -4.4168E-13 | 0 |
| 16 | 0 | 2.3013E-05 | 1.3235E-08 | 1.312E-10 | -4.8165E-13 | 0 |
| 22 | 0 | -8.0323E-06 | 4.7616E-08 | 4.3976E-11 | -1.2212E-12 | 6.888E-15 |
| 25 | 0 | 4.081E-05 | -1.277E-07 | 3.3658E-10 | -1.1136E-13 | 0 |
| 26 | 0 | 4.8962E-05 | -1.8533E-07 | 3.8538E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.249 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.485 | mm | 0.0619 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 34.004 | mm | 0.136 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.485 | mm | 0.0619 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 97.922 | mm | 0.392 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.485 | mm | 0.0619 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
