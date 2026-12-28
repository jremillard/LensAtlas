# Zoom lens, 16 elements, 12.239 to 98.02 mm, f/4.06 to 4.08

- lens: US10690895B2/example-6
- source: US10690895B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.239 to 98.02
- f_number: 4.06 to 4.08
- half_field_deg: 42.9 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 16 elements and 9 aspheric surfaces. The focal length is 12.239 to 98.02 mm at f/4.06
to 4.08, with a half field of 42.9 to 6.1 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 12.239 | 4.058 | 42.9 | 0.6 | 38.318 | 2.5 | 7.119 |
| 2 | 34.633 | 4.064 | 17.1 | 18.176 | 13.608 | 10.701 | 18.3 |
| 3 | 98.02 | 4.078 | 6.1 | 46.14 | 1 | 23.133 | 16.778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.71 | 2.2 | 1.85478 / 24.8 | element 1 |
| 2 | 58.604 | 5.389 | 1.497 / 81.61 | element 2 |
| 3 | 635.668 | 0.15 | air |  |
| 4 | 56.439 | 3.626 | 1.497 / 81.61 | element 3 |
| 5 | 140.492 | d5 | air |  |
| 6 | 200 | 1.8 | 1.7432 / 49.34 | element 4, asphere |
| 7 | 12.374 | 8.85 | air | asphere |
| 8 | -20.267 | 1.2 | 1.497 / 81.61 | element 5 |
| 9 | -332.236 | 3.198 | 1.85478 / 24.8 | element 6 |
| 10 | -23.822 | 1.064 | air |  |
| 11 | -17.262 | 1.2 | 1.7432 / 49.34 | element 7, asphere |
| 12 | -36.569 | d12 | air | asphere |
| 13 | infinity | 1.5 | air | stop |
| 14 | 20.06 | 4.952 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -155.822 | 1.782 | air | asphere |
| 16 | 34.309 | 4.568 | 1.48749 / 70.23 | element 9 |
| 17 | -46.826 | 0.417 | air |  |
| 18 | 173.112 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 12.971 | 4.545 | 1.497 / 81.61 | element 11 |
| 20 | 41.229 | 1 | air |  |
| 21 | 24.835 | 4.551 | 1.497 / 81.61 | element 12, asphere |
| 22 | -41.414 | d22 | air | asphere |
| 23 | 158.7 | 1 | 1.883 / 40.8 | element 13 |
| 24 | 12.593 | 2.082 | 1.89286 / 20.36 | element 14 |
| 25 | 18.843 | d25 | air |  |
| 26 | 38.408 | 1.4 | 1.92286 / 18.9 | element 15 |
| 27 | 32.34 | 6.75 | 1.497 / 81.61 | element 16 |
| 28 | -31.711 | 15.32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -4.9802E-06 | 2.743E-08 | -4.5015E-12 |
| 7 | 0 | -3.0291E-05 | -9.0575E-08 | -8.4857E-10 |
| 11 | 0 | 9.7473E-06 | -5.3009E-08 | -9.7378E-11 |
| 12 | 0 | -4.8913E-06 | -8.0015E-08 | 4.0951E-12 |
| 14 | 0 | -1.1749E-05 | -2.4832E-09 | -4.736E-11 |
| 15 | 0 | 1.8806E-05 | 6.4442E-09 | 1.5E-11 |
| 21 | 0 | -1.0679E-05 | 1.0015E-09 | 0 |
| 22 | 0 | 8.1649E-06 | 0 | 0 |
| 28 | 0 | 6.2872E-06 | -2.3159E-08 | 3.1313E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.239 | mm | 0.049 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.32 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 34.633 | mm | 0.139 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.32 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 98.02 | mm | 0.392 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.32 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
