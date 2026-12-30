# Zoom lens, 5 elements, 4.5 to 12.8 mm, f/3.2 to 5.9

- lens: US7760439B2/example-6
- source: US7760439B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.8
- f_number: 3.2 to 5.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
lens device and digital apparatus". It has 5 elements and 9 aspheric surfaces. The patent prints no
focal length; the table gives 4.506 mm. The focal length is 4.5 to 12.8 mm at f/3.2 to 5.9. The
table gives 3 positions.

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
| 1 | 4.5 | 3.2 | not given | 8.7 | 2.407 | 3.148 |
| 2 | 8.6 | 4.5 | not given | 3.241 | 6.207 | 3.021 |
| 3 | 12.8 | 5.9 | not given | 1.2 | 10.06 | 2.958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.793 | 0.8 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 4.496 | 0.931 | air |  |
| 3 | 6.117 | 1.425 | 1.80518 / 25.43 | element 2, asphere |
| 4 | 17.663 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.383 | 1.804 | 1.61154 / 61.22 | element 3, asphere |
| 7 | -4.476 | 0.352 | air | asphere |
| 8 | 25.245 | 0.8 | 1.80518 / 25.43 | element 4, asphere |
| 9 | 2.703 | d9 | air | asphere |
| 10 | 125.496 | 1.101 | 2.0017 / 20.6 | element 5, asphere |
| 11 | -24.236 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.12 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.59E-03 | -2.27E-05 | -6.39E-07 | 2.58E-08 |
| 3 | 0 | -8.05E-04 | -2.84E-04 | 8.24E-08 | 2.48E-07 |
| 4 | 0 | 7.26E-05 | -4.27E-04 | 2.03E-05 | -4.13E-07 |
| 6 | 0 | -3.78E-03 | -6.65E-04 | -8.12E-05 | -3.08E-05 |
| 7 | 0 | 1.04E-02 | -3.47E-03 | 3.74E-04 | -2.49E-05 |
| 8 | 0 | 1.62E-04 | -9.24E-04 | 1.22E-04 | 7.93E-05 |
| 9 | 0 | -6.97E-03 | 3.03E-03 | -5.57E-04 | 2.3E-04 |
| 10 | 0 | 2.55E-03 | 7.64E-05 | -8.03E-06 | 6.51E-07 |
| 11 | 0 | 2.77E-03 | 1.86E-04 | -2.56E-05 | 1.94E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | last thickness of the lens table in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.0602 | printed | last thickness of the lens table in text.md |
| f_3 | focal length | position 3 | 12.8 | mm | 0.0512 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.506 mm follows from the table.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
