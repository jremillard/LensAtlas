# Projection lens, 9 elements, 19.97 mm, f/3

- lens: US5973848A/embodiment-1-lens-table-7
- source: US5973848A
- example: Embodiment 1 lens table 7, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.97
- f_number: 3
- half_field_deg: 40.91
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens
system and multivision projection display apparatus". It has 9 elements and 4 aspheric surfaces. The
focal length is 19.97 mm at f/3, with a half field of 40.91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.91 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10133.99691 | 6.44 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 918.67295 | 0.3 | air | asphere |
| 3 | 91.29158 | 2.5 | 1.6968 / 55.5 | element 2 |
| 4 | 30.55128 | 8.03 | air |  |
| 5 | 82.06807 | 2.5 | 1.61293 / 37 | element 3 |
| 6 | 57.09781 | 0.8 | air |  |
| 7 | 63.1729 | 2.5 | 1.63854 / 55.4 | element 4 |
| 8 | 34.25805 | 48.5 | air |  |
| 9 | 55.99976 | 4.5 | 1.69894 / 30.1 | element 5 |
| 10 | -159.05328 | 4.96 | air |  |
| 11 | infinity | 25.7 | air | stop |
| 12 | -38.41747 | 4.5 | 1.78472 / 25.7 | element 6 |
| 13 | 34.29676 | 12.54 | 1.6968 / 55.5 | element 7 |
| 14 | -82.22438 | 0.3 | air |  |
| 15 | 51.10917 | 16 | 1.63854 / 55.4 | element 8 |
| 16 | -64.18314 | 0.3 | air |  |
| 17 | 86.97034 | 2.8 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 458.41195 | 11 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 7.641306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 29 | 8.18671E-06 | -5.6906E-09 | 3.7635E-12 | -8.00916E-16 |
| 2 | 29 | 7.1991E-06 | -6.65014E-09 | 5.40966E-12 | -1.91931E-15 |
| 17 | -30.61878 | 9.30485E-06 | -2.04868E-08 | -2.10749E-11 | 2.97159E-14 |
| 18 | 29 | 1.08415E-05 | -1.51952E-08 | -2.10847E-11 | 3.1066E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.97 | mm | 0.0799 | printed | lens table of Embodiment 1 lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
