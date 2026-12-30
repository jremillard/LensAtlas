# Zoom lens, 9 elements, 36 to 102 mm, f/3.57 to 10.11

- lens: US4909613A/example-4
- source: US4909613A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.57 to 10.11
- half_field_deg: 30.6 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens". It has 9 elements and 3 aspheric
surfaces. The focal length is 36 to 102 mm at f/3.57 to 10.11, with a half field of 30.6 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 |
|---|---|---|---|---|---|
| 1 | 36 | 3.57 | 30.6 | 14.516 | 0.467739 |
| 2 | 60.597 | not given | not given | 5.677 | 23.93033 |
| 3 | 102 | 10.11 | 12 | 0.426 | 63.414962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.444 | 2.32 | 1.80518 / 25.5 | element 1 |
| 2 | 86.261 | 1.81 | air |  |
| 3 | -34.563 | 3.93 | 1.835 / 43 | element 2, asphere |
| 4 | 186.174 | 4.41 | air |  |
| 5 | 50.424 | 2.5 | 1.51823 / 59 | element 3, asphere |
| 6 | -15.427 | 0.5 | air |  |
| 7 | -13.214 | 1.18 | 1.80518 / 25.5 | element 4 |
| 8 | -209.816 | 0.42 | air |  |
| 9 | 96.471 | 2 | 1.835 / 43 | element 5 |
| 10 | -18.001 | d10 | air | asphere |
| 11 | -75.796 | 3 | 1.5927 / 35.5 | element 6 |
| 12 | -24.655 | 1.43 | air |  |
| 13 | -56.269 | 1.15 | 1.7725 / 49.6 | element 7 |
| 14 | 101.682 | 6.3 | air |  |
| 15 | -14.897 | 1.6 | 1.7725 / 49.6 | element 8 |
| 16 | 158.079 | 5.5 | 1.84666 / 23.8 | element 9 |
| 17 | -51.777 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.58663E-07 | -1.82071E-09 | -1.59764E-09 |
| 5 | 0 | -3.55818E-06 | 9.41893E-08 | 5.63982E-09 |
| 10 | 0 | 1.7705E-05 | 1.72229E-07 | -3.04356E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 60.597 | mm | 0.242 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
