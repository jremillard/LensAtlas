# Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.71

- lens: US7199941B2/table-1
- source: US7199941B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.1
- f_number: 1.85 to 2.71
- half_field_deg: 31.89 to 3.315
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 9.1 mm at f/1.85 to 2.71, with a half field of 31.89 to 3.315
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 31.89 | 0.145 | 2.942 | 0.928 | 1.067 |
| 2 | 4.09 | 2.12 | 7.52 | 2.155 | 0.932 | 0.218 | 1.777 |
| 3 | 9.1 | 2.71 | 3.315 | 2.941 | 0.145 | 1.1 | 0.895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5708 | 0.145 | 1.84666 / 23.8 | element 1 |
| 2 | 3.5732 | 0.636 | 1.65160 / 58.4 | element 2 |
| 3 | -70.9054 | 0.036 | air |  |
| 4 | 3.8962 | 0.458 | 1.88300 / 40.8 | element 3 |
| 5 | 18.9049 | d5 | air |  |
| 6 | 18.9049 | 0.073 | 1.88300 / 40.8 | element 4 |
| 7 | 1.4342 | 0.315 | air |  |
| 8 | -1.5150 | 0.073 | 1.83500 / 43.0 | element 5 |
| 9 | 1.9086 | 0.315 | 1.92286 / 20.9 | element 6 |
| 10 | -5.7958 | d10 | air |  |
| 11 | infinity | 0.364 | air | stop |
| 12 | 1.6403 | 1.364 | 1.80610 / 40.7 | element 7, asphere |
| 13 | -18.1133 | 0.185 | 1.84666 / 23.8 | element 8 |
| 14 | 1.3301 | 0.091 | air |  |
| 15 | 1.7547 | 0.367 | 1.48749 / 70.4 | element 9 |
| 16 | -8.9227 | d16 | air |  |
| 17 | 1.6700 | 0.467 | 1.48749 / 70.4 | element 10, asphere |
| 18 | -6.6899 | d18 | air |  |
| 19 | infinity | 0.374 | 1.55671 / 58.6 | prism, filter or cover glass |
| 20 | infinity | 0.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -1.082736 | 1.23738E-02 | 1.75719E-03 | 3.61262E-04 |
| 17 | 0.220865 | -4.10063E-02 | -9.91149E-03 | 3.74162E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00567 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.567 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 4.09 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.567 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.1 | mm | 0.0364 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.567 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
