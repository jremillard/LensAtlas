# Camera lens, 12 elements, 5.944 to 17.832 mm, f/3.341 to 5.1

- lens: US7369322B2/example-4
- source: US7369322B2
- example: Example 4, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.944 to 17.832
- f_number: 3.341 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system and image pickup
apparatus". It has 12 elements and 5 aspheric surfaces. The focal length is 5.944 to 17.832 mm at
f/3.341 to 5.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.944 | 3.341 | not given | 5.722 | 0.637 | 6.115 | 5.357 | 1.969 | 0.507933 |
| 2 | 10.046 | 4.152 | not given | 3.435 | 2.924 | 3.828 | 2.939 | 6.674 | 0.514424 |
| 3 | 17.832 | 5.1 | not given | 0.5 | 5.859 | 0.893 | 1.5 | 11.048 | 0.515357 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 351.165 | 0.7 | 1.7725 / 49.36 | element 1 |
| 2 | 6.797 | 2.565 | air | asphere |
| 3 | infinity | 6.546 | 1.84666 / 23.78 |  |
| 4 | infinity | d4 | air |  |
| 5 | 40.391 | 1.447 | 1.497 / 81.61 | element 2 |
| 6 | -15.211 | 0.1 | air |  |
| 7 | 12.74 | 0.6 | 1.84666 / 23.78 | element 3 |
| 8 | 7.254 | 1.743 | 1.883 / 40.8 | element 4 |
| 9 | -294.605 | d9 | air |  |
| 10 | -20.503 | 0.6 | 1.883 / 40.8 | element 5 |
| 11 | 13.04 | 0.441 | air |  |
| 12 | -88.155 | 1.315 | 1.84666 / 23.78 | element 6 |
| 13 | -5.268 | 0.6 | 1.883 / 40.8 | element 7 |
| 14 | -3386.97 | 0.3 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 17.803 | 2.21 | 1.58913 / 61.24 | element 8, asphere |
| 17 | -9.353 | 0.1 | air |  |
| 18 | 20.547 | 2.283 | 1.497 / 81.61 | element 9 |
| 19 | -8.786 | 0.6 | 1.84666 / 23.78 | element 10 |
| 20 | -46.224 | d20 | air |  |
| 21 | 30.062 | 0.85 | 1.6028 / 28.3 | element 11, asphere |
| 22 | 7.837 | d22 | air | asphere |
| 23 | 164.68 | 2.198 | 1.6028 / 28.3 | element 12, asphere |
| 24 | -11.057 | 3.401 | air |  |
| 25 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.000310989 | -5.45204e-06 | 3.83127e-08 | -3.88721e-09 |
| 16 | 0 | -0.000194994 | -4.16737e-06 | 4.03009e-07 | -1.22878e-08 |
| 21 | 0 | 0.000350328 | 2.0476e-06 | 3.61188e-07 |  |
| 22 | 0 | 0.000613304 | -1.91427e-06 | 7.48724e-07 |  |
| 23 | 0 | -0.000144805 | 1.40616e-06 | -6.15318e-09 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.944 | mm | 0.0238 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.046 | mm | 0.0402 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.832 | mm | 0.0713 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
