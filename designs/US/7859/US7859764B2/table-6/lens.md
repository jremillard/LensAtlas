# Zoom lens, 5 elements, 4.50 to 12.36 mm, f/3.40 to 5.90

- lens: US7859764B2/table-6
- source: US7859764B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.50 to 12.36
- f_number: 3.40 to 5.90
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable-power optical system, image
pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.50 to 12.36 mm at f/3.40 to 5.90.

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
| 1 | 4.50 | 3.40 | 9.609 | 4.522 |
| 2 | 8.55 | 4.68 | 3.119 | 8.100 |
| 3 | 12.36 | 5.90 | 0.899 | 11.462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.561 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.465 | 1.634 | air | asphere |
| 3 | 9.74 | 1.42 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -650.837 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.402 | 3.156 | 1.58913 / 61.24 | element 3, asphere |
| 7 | -3.501 | 0.239 | air | asphere |
| 8 | -3.676 | 0.917 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 5.112 | d9 | air | asphere |
| 10 | 13.809 | 1.494 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -21.034 | 0.868 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.540 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.96E-03 | 3.23E-04 | -1.59E-05 | -2.64E-07 | 4.49E-08 | -9.39E-10 |
| 2 | 0 | -4.9E-03 | -1.09E-04 | 1.08E-04 | -1.52E-05 | 5.09E-07 | -2.75E-09 |
| 3 | 0 | -7.82E-04 | -3.18E-04 | 3.34E-05 | 5.06E-06 | -9.75E-07 | 3.5E-08 |
| 4 | 0 | -6.66E-04 | -4.55E-04 | 9.02E-05 | -6.65E-06 | 2.61E-08 | 6.75E-09 |
| 6 | 0 | -9.33E-04 | -1.47E-03 | 1.9E-03 | -1.24E-03 | 3.67E-04 | -4.12E-05 |
| 7 | 0 | 1.19E-02 | -2.63E-04 | -3.89E-04 | 2.54E-05 | 6.21E-05 | -1.55E-05 |
| 8 | 0 | 7.6E-03 | -1.38E-04 | 1.57E-03 | -1.44E-03 | 4.84E-04 | -5.54E-05 |
| 9 | 0 | 3.14E-03 | 1.89E-03 | 1.7E-03 | -1.34E-03 | 3.28E-04 | -6.91E-06 |
| 10 | 0 | 1.41E-03 | -1.49E-03 | 4.8E-04 | -5.83E-05 | 3.08E-06 | -5.58E-08 |
| 11 | 0 | 5.71E-03 | -3.24E-03 | 7.5E-04 | -5.41E-05 | -3.69E-07 | 1.25E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50 | mm | 0.018 | printed | text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.540 | mm | 0.02 | printed | text.md |
| f_2 | focal length | position 2 | 8.55 | mm | 0.0342 | printed | text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.540 | mm | 0.02 | printed | text.md |
| f_3 | focal length | position 3 | 12.36 | mm | 0.0494 | printed | text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.540 | mm | 0.0532 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
