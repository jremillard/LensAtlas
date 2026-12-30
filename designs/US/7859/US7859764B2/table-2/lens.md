# Zoom lens, 5 elements, 4.19 to 11.51 mm, f/3.29 to 5.90

- lens: US7859764B2/table-2
- source: US7859764B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 11.51
- f_number: 3.29 to 5.90
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable-power optical system, image
pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.19 to 11.51 mm at f/3.29 to 5.90.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d9 |
|---|---|---|---|---|
| 1 | 4.19 | 3.29 | 8.213 | 2.594 |
| 2 | 7.96 | 4.63 | 2.765 | 5.975 |
| 3 | 11.51 | 5.90 | 0.900 | 9.144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.308 | 0.6 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.302 | 1.628 | air | asphere |
| 3 | 9.74 | 1.297 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -711.894 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.445 | 2.937 | 1.58913 / 61.24 | element 3, asphere |
| 7 | -4.211 | 0.555 | air | asphere |
| 8 | -7.737 | 1.245 | 1.80542 / 26.12 | element 4, asphere |
| 9 | 5.366 | d9 | air | asphere |
| 10 | 13.711 | 1.424 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -35.05 | 1.468 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.540 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.86E-03 | 3.37E-04 | -1.61E-05 | -2.76E-07 | 4.51E-08 | -9.37E-10 |
| 2 | 0 | -5.83E-03 | -8.8E-05 | 1.09E-04 | -1.64E-05 | 6.26E-07 | -1.13E-08 |
| 3 | 0 | -1.91E-03 | -4.45E-04 | 3.88E-05 | 4.5E-06 | -1.05E-06 | 4.37E-08 |
| 4 | 0 | -1.66E-03 | -5.02E-04 | 8.43E-05 | -6.47E-06 | 5.94E-08 | 6.29E-09 |
| 6 | 0 | -2.05E-03 | -1.5E-03 | 1.82E-03 | -1.22E-03 | 3.78E-04 | -4.45E-05 |
| 7 | 0 | 8.81E-03 | -8.32E-04 | -3E-04 | 1.61E-05 | 4.68E-05 | -8.18E-06 |
| 8 | 0 | 4.97E-03 | -2.07E-03 | 1.41E-03 | -1.18E-03 | 4.72E-04 | -5.54E-05 |
| 9 | 0 | 5.5E-03 | -2.14E-04 | 1.74E-03 | -1.17E-03 | 3.28E-04 | -6.91E-06 |
| 10 | 0 | 5.23E-03 | -1.39E-03 | 4.25E-04 | -5.61E-05 | 3.48E-06 | -7.89E-08 |
| 11 | 0 | 9.7E-03 | -2.51E-03 | 5.54E-04 | -3.79E-05 | -9.94E-07 | 1.61E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0263 | printed | text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.540 | mm | 0.0213 | printed | text.md |
| f_2 | focal length | position 2 | 7.96 | mm | 0.0489 | printed | text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.540 | mm | 0.02 | printed | text.md |
| f_3 | focal length | position 3 | 11.51 | mm | 0.059 | printed | text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.540 | mm | 0.02 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
