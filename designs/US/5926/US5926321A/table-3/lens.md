# Eyepiece, 6 elements, 21.62 mm, f/3.6

- lens: US5926321A/table-3
- source: US5926321A
- example: Table 3, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.62
- f_number: 3.6
- half_field_deg: 55.3
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Mitsubishi Denki Kabushiki Kaisha from the patent "Ocular optical system and ocular
image display apparatus". It has 6 elements and 4 aspheric surfaces. The focal length is 21.62 mm at
f/3.6, with a half field of 55.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air |  |
| 2 | -83.3874 | 1.178085 | 1.80518 / 25.46 | element 1 |
| 3 | -101.5613 | 4.911443 | 1.83481 / 42.7 | element 2 |
| 4 | -24.50339 | 0.1973921 | air |  |
| 5 | -71.52993 | 1.415256 | 1.80518 / 25.46 | element 3, asphere |
| 6 | -1072.932 | 0.1991061 | air | asphere |
| 7 | 576.4792 | 1.495441 | 1.804 / 46.6 | element 4, asphere |
| 8 | -51.74215 | 0.1961301 | air | asphere |
| 9 | 30.16041 | 16.39692 | 1.88067 / 41.01 | element 5 |
| 10 | -45.23118 | 1.446452 | 1.92286 / 20.88 | element 6 |
| 11 | 28.08398 | 9.164111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -13.34598 | -4.708608E-06 | 1.306524E-07 | 6.222581E-11 | -1.615528E-12 |
| 6 | -414339.1 | -2.340399E-05 | 6.35461E-08 | 2.807194E-10 | -1.45533E-12 |
| 7 | 548.5979 | 4.669699E-05 | 1.637019E-07 | -2.126294E-09 | 3.262974E-12 |
| 8 | -3.475104 | 8.52946E-05 | 4.682498E-08 | -1.650631E-09 | 2.153772E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.62 | mm | 0.0865 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
