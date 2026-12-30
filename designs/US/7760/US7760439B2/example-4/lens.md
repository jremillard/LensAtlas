# Zoom lens, 6 elements, 4.6 to 13 mm, f/3 to 5.4

- lens: US7760439B2/example-4
- source: US7760439B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 13
- f_number: 3 to 5.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
lens device and digital apparatus". It has 6 elements and 12 aspheric surfaces. The patent prints no
focal length; the table gives 4.552 mm. The focal length is 4.6 to 13 mm at f/3 to 5.4. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.6 | 3 | not given | 9.141 | 2.58 | 0.624 |
| 2 | 9.1 | 4.5 | not given | 3.905 | 0.711 | 7.729 |
| 3 | 13 | 5.4 | not given | 1.5 | 5.287 | 5.558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.573 | 0.7 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 3.571 | 1.41 | air | asphere |
| 3 | 5.935 | 1.507 | 1.7985 / 22.6 | element 2, asphere |
| 4 | 10.024 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.177 | 2.319 | 1.58913 / 61.24 | element 3, asphere |
| 7 | -7.159 | 0.145 | air | asphere |
| 8 | -20.246 | 0.7 | 1.72009 / 25.79 | element 4, asphere |
| 9 | 5.554 | d9 | air | asphere |
| 10 | 20.738 | 0.7 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 10.113 | d11 | air | asphere |
| 12 | 20.533 | 2.126 | 1.5834 / 30.23 | element 6, asphere |
| 13 | -14.849 | 2.038 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.12 |  |
| 15 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.54E-03 | -1.71E-04 | 5.43E-06 | -5.04E-08 |
| 2 | 0 | -2.14E-03 | 4.64E-04 | -3.81E-05 | -5.43E-07 |
| 3 | 0 | -3.59E-03 | 3.61E-04 | -1.06E-05 | -6.74E-07 |
| 4 | 0 | -2.88E-03 | 2.18E-04 | -7.21E-06 | -6.53E-07 |
| 6 | 0 | -8.32E-04 | -9.94E-06 | -2.17E-05 | 2.15E-07 |
| 7 | 0 | 4.49E-03 | -1.35E-03 | 3.38E-04 | -3.55E-05 |
| 8 | 0 | 1.36E-03 | -1.98E-03 | 6.65E-04 | -8.78E-05 |
| 9 | 0 | 6.54E-03 | -1.89E-05 | 5.38E-04 | -4.78E-05 |
| 10 | 0 | 2.19E-04 | 3.83E-04 | -1.72E-05 | -2.7E-06 |
| 11 | 0 | 4.28E-04 | 3.85E-04 | 9.31E-08 | -4.19E-06 |
| 12 | 0 | 1.03E-03 | -2.23E-04 | 3.52E-05 | -1.13E-06 |
| 13 | 0 | 2.56E-03 | -5.25E-04 | 5.83E-05 | -1.44E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.0593 | printed | last thickness of the lens table in text.md |
| f_2 | focal length | position 2 | 9.1 | mm | 0.0364 | printed | last thickness of the lens table in text.md |
| f_3 | focal length | position 3 | 13 | mm | 0.052 | printed | last thickness of the lens table in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54 | mm | 0.031 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54 | mm | 0.03 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.552 mm follows from the table.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
