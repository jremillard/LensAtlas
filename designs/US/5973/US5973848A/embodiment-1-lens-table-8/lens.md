# Projection lens, 9 elements, 20.09 mm, f/3

- lens: US5973848A/embodiment-1-lens-table-8
- source: US5973848A
- example: Embodiment 1 lens table 8, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.09
- f_number: 3
- half_field_deg: 40.73
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 20.09 mm at f/3, with a half field of 40.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.73 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.02814 | 7 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 139.13222 | 0.3 | air | asphere |
| 3 | 81.27125 | 2 | 1.6968 / 55.5 | element 2 |
| 4 | 33.51374 | 7.13 | air |  |
| 5 | 76.74242 | 2 | 1.61293 / 37 | element 3 |
| 6 | 46.43924 | 1.53 | air |  |
| 7 | 59.69807 | 2 | 1.63854 / 55.4 | element 4 |
| 8 | 35.34112 | 55 | air |  |
| 9 | 42.28191 | 4 | 1.69894 / 30.1 | element 5 |
| 10 | -498.63001 | 2.15 | air |  |
| 11 | infinity | 26.03 | air | stop |
| 12 | -30.0967 | 3.01 | 1.78472 / 25.7 | element 6 |
| 13 | 32.81563 | 12.45 | 1.6968 / 55.5 | element 7 |
| 14 | -59.44211 | 0.5 | air |  |
| 15 | 47.9845 | 15 | 1.63854 / 55.4 | element 8 |
| 16 | -69.20724 | 0.3 | air |  |
| 17 | 88.27549 | 2.78 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 643.08057 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 |  |
| 20 | infinity | 9.140723 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 17.041178 | 5.91051E-06 | -4.87677E-09 | 3.02565E-12 | -3.40027E-16 |
| 2 | 0.986328 | 6.21784E-06 | -9.17537E-09 | 9.3619E-12 | -3.2204E-15 |
| 17 | -29.95162 | 6.65213E-06 | -1.90228E-08 | -9.91913E-12 | 1.83491E-14 |
| 18 | 30 | 8.99955E-06 | -1.29477E-08 | -1.00556E-11 | 1.85599E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.09 | mm | 0.0804 | printed | lens table of Embodiment 1 lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
