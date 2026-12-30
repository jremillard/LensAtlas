# Zoom lens, 5 elements, 4.25 to 11.68 mm, f/3.35 to 5.91

- lens: US7859764B2/table-4
- source: US7859764B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 11.68
- f_number: 3.35 to 5.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable-power optical system, image
pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.25 to 11.68 mm at f/3.35 to 5.91.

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
| 1 | 4.25 | 3.35 | 9.219 | 2.510 |
| 2 | 8.06 | 4.66 | 3.033 | 6.159 |
| 3 | 11.68 | 5.91 | 0.901 | 9.588 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.169 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.402 | 1.646 | air | asphere |
| 3 | 9.74 | 1.43 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -76.843 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.023 | 2.368 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -3.666 | 0.329 | air | asphere |
| 8 | -6.703 | 1.463 | 1.80542 / 26.12 | element 4, asphere |
| 9 | 5.672 | d9 | air | asphere |
| 10 | 11.301 | 1.347 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 179.687 | 2.365 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.540 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.34E-03 | 3.04E-04 | -1.58E-05 | -2.04E-07 | 4.16E-08 | -8.89E-10 |
| 2 | 0 | -5.94E-03 | -8.8E-05 | 1.23E-04 | -1.73E-05 | 6.06E-07 | -5.66E-09 |
| 3 | 0 | -1.92E-03 | -3.98E-04 | 4.43E-05 | 4.47E-06 | -9.94E-07 | 3.82E-08 |
| 4 | 0 | -1.25E-03 | -5.06E-04 | 9.02E-05 | -6.34E-06 | 5.21E-08 | 4.68E-09 |
| 6 | 0 | -2.45E-03 | -1.67E-03 | 1.85E-03 | -1.23E-03 | 3.67E-04 | -4.17E-05 |
| 7 | 0 | 1.18E-02 | -5.49E-04 | -4.37E-04 | 3.16E-05 | 4.01E-05 | -7.46E-06 |
| 8 | 0 | 4.02E-03 | -5.31E-04 | 1.42E-03 | -1.32E-03 | 4.79E-04 | -5.54E-05 |
| 9 | 0 | 4.51E-03 | 1.24E-03 | 1.58E-03 | -1.18E-03 | 3.28E-04 | -6.91E-06 |
| 10 | 0 | 6.71E-03 | -1.49E-03 | 3.86E-04 | -5.23E-05 | 3.41E-06 | -8E-08 |
| 11 | 0 | 1.04E-02 | -2.06E-03 | 4.45E-04 | -4.18E-05 | 5.49E-07 | 9.29E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.540 | mm | 0.02 | printed | text.md |
| f_2 | focal length | position 2 | 8.06 | mm | 0.0322 | printed | text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.540 | mm | 0.0313 | printed | text.md |
| f_3 | focal length | position 3 | 11.68 | mm | 0.0467 | printed | text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.540 | mm | 0.0608 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
