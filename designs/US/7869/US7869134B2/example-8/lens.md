# Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.0 to 6.0

- lens: US7869134B2/example-8
- source: US7869134B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.8
- f_number: 3.0 to 6.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
lens system and digital apparatus". It has 5 elements and 6 aspheric surfaces. The focal length is
4.5 to 12.8 mm at f/3.0 to 6.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 4.5 | 3.0 | 7.870 | 1.400 | 2.730 |
| 2 | 9.0 | 4.7 | 3.148 | 6.570 | 1.607 |
| 3 | 12.8 | 6.0 | 1.400 | 9.596 | 1.002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.949 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.617 | 2.017 | 1.5834 / 30.23 | element 2 |
| 3 | 21.591 | d3 | air | asphere |
| 4 | infinity | 0.1 | air | stop |
| 5 | 3.15 | 2.192 | 1.85 / 40.04 | element 3, asphere |
| 6 | -6.648 | 0.807 | 1.84666 / 23.82 | element 4 |
| 7 | 3.698 | d7 | air | asphere |
| 8 | -23.875 | 1.589 | 1.5834 / 30.23 | element 5, asphere |
| 9 | -4.277 | d9 | air | asphere |
| 10 | infinity | 0.5 | 1.5168 / 64.12 |  |
| 11 | infinity | 0.500 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.19E-03 | -6.14E-05 | 3.29E-06 | -6.94E-08 |
| 3 | 0 | 3.27E-04 | -1.11E-04 | 1.23E-05 | -4.6E-07 |
| 5 | 0 | -2.89E-04 | -2.87E-04 | 1.83E-04 | -4.89E-05 |
| 7 | 0 | 1.22E-02 | 1.27E-03 | 6.15E-04 | -5.32E-05 |
| 8 | 0 | 1.13E-03 | -2.7E-04 | 2.04E-05 | 6.32E-08 |
| 9 | 0 | 5.08E-03 | -2.17E-04 | -5.6E-06 | 1.58E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.05 | printed | text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.500 | mm | 0.0308 | printed | text.md |
| f_2 | focal length | position 2 | 9.0 | mm | 0.05 | printed | text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.500 | mm | 0.02 | printed | text.md |
| f_3 | focal length | position 3 | 12.8 | mm | 0.0512 | printed | text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.500 | mm | 0.0539 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
