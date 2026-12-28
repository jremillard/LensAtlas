# Zoom lens, 6 elements, 4.38 to 20.61 mm, f/2.15 to 5.52

- lens: US7978420B2/embodiment-4
- source: US7978420B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 20.61
- f_number: 2.15 to 5.52
- half_field_deg: 43.04 to 10.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 8 aspheric surfaces. The focal length is 4.38 to 20.61 mm at f/2.15 to 5.52, with a half field
of 43.04 to 10.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 2.15 | 43.04 | 15.598 | 3.982 | 2.025 | 0.030467 |
| 2 | 9.49 | 3.25 | 21.95 | 6.224 | 10.19 | 1.5 | -0.009714 |
| 3 | 20.61 | 5.52 | 10.43 | 1.443 | 21.954 | 1.6 | 0.010632 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.035 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.017 | 1.706 | air | asphere |
| 3 | 8.1534 | 1.694 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 13.7212 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.994 | 1.7 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -100 | 0.1 | air | asphere |
| 8 | 8.346 | 1.673 | 1.72916 / 54.67 | element 4 |
| 9 | 28.702 | 0.1 | air |  |
| 10 | 10.383 | 0.427 | 1.82114 / 24.06 | element 5 |
| 11 | 3.852 | d11 | air | asphere |
| 12 | 26.73 | 1.65 | 1.76802 / 49.24 | element 6, asphere |
| 13 | -21.305 | d13 | air |  |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.72 | air |  |
| 16 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 17 | infinity | 0.6 | air |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.295 | -9.8787E-05 | 3.3542E-06 | -1.5746E-07 | 1.4098E-09 |
| 2 | -0.34513 | -1.1329E-03 | 5.9182E-05 | -1.6953E-06 | -5.9497E-09 |
| 3 | -0.1792 | -1.4052E-03 | 5.9576E-05 | -1.7207E-06 | 2.0002E-08 |
| 4 | -9.8487 | -7.6071E-04 | 3.9461E-05 | -1.5936E-06 | 2.5662E-08 |
| 6 | -0.50232 | -2.4883E-04 | -1.9188E-05 | 0 | 0 |
| 7 | -129.29 | -3.7051E-04 | 5.2448E-06 | 0 | 0 |
| 11 | 0.35885 | 1.0322E-03 | 2.2883E-05 | 0 | 0 |
| 12 | 0 | -3.8673E-04 | 2.9998E-05 | -1.2342E-06 | 1.9346E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 20.61 | mm | 0.0824 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
