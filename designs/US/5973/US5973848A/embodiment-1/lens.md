# Projection lens, 9 elements, 20.1 mm, f/3

- lens: US5973848A/embodiment-1
- source: US5973848A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.1
- f_number: 3
- half_field_deg: 40.72
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 20.1 mm at f/3, with a half field of 40.72 degrees.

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
- Half field: 40.72 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.53758 | 6.52 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 124.56847 | 0.3 | air | asphere |
| 3 | 80.12001 | 2 | 1.6968 / 55.5 | element 2 |
| 4 | 33.49008 | 8.37 | air |  |
| 5 | 97.73254 | 2 | 1.61293 / 37 | element 3 |
| 6 | 54.64791 | 0.3 | air |  |
| 7 | 57.54407 | 2 | 1.63854 / 55.4 | element 4 |
| 8 | 37.18815 | 55 | air |  |
| 9 | 40.36627 | 2.83 | 1.80518 / 25.5 | element 5 |
| 10 | 253.86377 | 0.3 | air |  |
| 11 | infinity | 25.92 | air | stop |
| 12 | -32.91364 | 2 | 1.80518 / 25.5 | element 6 |
| 13 | 30.11748 | 12.65 | 1.713 / 53.9 | element 7 |
| 14 | -63.30667 | 0.5 | air |  |
| 15 | 49.75426 | 14.43 | 1.6968 / 55.5 | element 8 |
| 16 | -75.75062 | 0.3 | air |  |
| 17 | 88.037 | 2.9 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 676.25798 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 9.145628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 14.049951 | 5.11784E-06 | -3.24162E-09 | 1.73489E-12 | -2.19309E-16 |
| 2 | -0.947031 | 4.90511E-06 | -4.46777E-09 | 3.04698E-12 | -6.36315E-16 |
| 17 | -30 | 2.13445E-06 | -1.13398E-08 | -1.10003E-12 | 6.2664E-15 |
| 18 | 30 | 4.20107E-06 | -3.3876E-09 | -5.29001E-12 | 8.78067E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.1 | mm | 0.0804 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the enlargement on the screen, 22.73.
