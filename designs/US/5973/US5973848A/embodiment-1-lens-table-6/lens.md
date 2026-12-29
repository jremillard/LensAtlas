# Projection lens, 9 elements, 20 mm, f/3

- lens: US5973848A/embodiment-1-lens-table-6
- source: US5973848A
- example: Embodiment 1 lens table 6, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 3
- half_field_deg: 40.87
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 20 mm at f/3, with a half field of 40.87 degrees.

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
- Half field: 40.87 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 699.24232 | 6.41 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 412.01572 | 0.3 | air | asphere |
| 3 | 80.66004 | 2.5 | 1.6968 / 55.5 | element 2 |
| 4 | 31.67874 | 7.54 | air |  |
| 5 | 78.7023 | 2.5 | 1.61293 / 37 | element 3 |
| 6 | 52.55744 | 1.2 | air |  |
| 7 | 62.73434 | 2.5 | 1.63854 / 55.4 | element 4 |
| 8 | 33.61138 | 50 | air |  |
| 9 | 44.45248 | 4 | 1.69894 / 30.1 | element 5 |
| 10 | -312.40651 | 0.72 | air |  |
| 11 | infinity | 27.53 | air | stop |
| 12 | -32.78267 | 2.5 | 1.78472 / 25.7 | element 6 |
| 13 | 33.16621 | 12.21 | 1.6968 / 55.5 | element 7 |
| 14 | -61.8731 | 0.3 | air |  |
| 15 | 47.63476 | 15 | 1.63854 / 55.4 | element 8 |
| 16 | -71.98256 | 0.3 | air |  |
| 17 | 82.98694 | 2.79 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 459.11977 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 9.147692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 16.490954 | 8.08713E-06 | -6.18187E-09 | 4.02789E-12 | -7.20705E-16 |
| 2 | 0.070528 | 7.73877E-06 | -9.19467E-09 | 8.30007E-12 | -2.85502E-15 |
| 17 | -30 | 8.7363E-06 | -2.40649E-08 | -1.31285E-11 | 2.72775E-14 |
| 18 | 30 | 1.0444E-05 | -1.75524E-08 | -1.28337E-11 | 2.64017E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | lens table of Embodiment 1 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
