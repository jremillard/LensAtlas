# Projection lens, 9 elements, 20.09 mm, f/3

- lens: US5973848A/embodiment-1-lens-table-4
- source: US5973848A
- example: Embodiment 1 lens table 4, in text.md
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
| 1 | 169.48326 | 7 | 1.49091 / 57.8 | element 1, asphere |
| 2 | 143.16057 | 0.3 | air | asphere |
| 3 | 81.47967 | 2 | 1.6968 | element 2 |
| 4 | 33.42615 | 5.88 | air |  |
| 5 | 59.97288 | 2 | 1.61293 / 37 | element 3 |
| 6 | 47.80968 | 2.55 | air |  |
| 7 | 76.91826 | 2 | 1.63854 / 55.4 | element 4 |
| 8 | 35.11541 | 55 | air |  |
| 9 | 41.53543 | 3.5 | 1.69894 / 30.1 | element 5 |
| 10 | -604.13521 | 1.99 | air |  |
| 11 | infinity | 25.79 | air | stop |
| 12 | -30.31429 | 2.79 | 1.78472 / 25.7 | element 6 |
| 13 | 31.43325 | 12.65 | 1.6968 / 55.5 | element 7 |
| 14 | -60.88761 | 0.5 | air |  |
| 15 | 48.60276 | 15 | 1.6485 / 53 | element 8 |
| 16 | -69.43146 | 0.3 | air |  |
| 17 | 82.49091 | 2.82 | 1.49091 / 57.8 | element 9, asphere |
| 18 | 444.10635 | 6 | air | asphere |
| 19 | infinity | 38 | 1.5168 / 64.2 |  |
| 20 | infinity | 9.141157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 19.072972 | 5.95539E-06 | -4.35982E-09 | 2.57916E-12 | -3.53528E-16 |
| 2 | 3.594281 | 5.99511E-06 | -7.21013E-09 | 6.28832E-12 | -1.95026E-15 |
| 17 | -27.952219 | 4.44726E-06 | -1.67489E-08 | -3.47749E-12 | 1.14415E-14 |
| 18 | 30 | 5.67467E-06 | -7.95368E-09 | -7.81468E-12 | 1.44074E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.09 | mm | 0.0804 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
