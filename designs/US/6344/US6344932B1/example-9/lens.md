# Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.57

- lens: US6344932B1/example-9
- source: US6344932B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.57
- half_field_deg: 27.8 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to
2.57, with a half field of 27.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 27.8 | 0.14 | 2.77 | 1.15 | 0.61 | 0.842062 |
| 2 | 5.87 | not given | not given | 2.12 | 0.78 | 0.52 | 1.24 | 0.847781 |
| 3 | 9.67 | 2.57 | 3.1 | 2.5 | 0.41 | 1.31 | 0.45 | 0.832864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.506 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.741 | 0.98 | 1.696797 / 55.5 | element 2 |
| 3 | -38.186 | 0.05 | air |  |
| 4 | 3.371 | 0.61 | 1.696797 / 55.5 | element 3 |
| 5 | 8.534 | d5 | air |  |
| 6 | 4.957 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.116 | 0.46 | air |  |
| 8 | -1.299 | 0.26 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.712 | 0.42 | 1.84666 / 23.8 | element 6 |
| 10 | 25.797 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.266 | 0.9 | 1.552324 / 63.8 | element 7, asphere |
| 13 | -5.872 | 0.04 | air | asphere |
| 14 | 2.151 | 0.15 | 1.84666 / 23.8 | element 8 |
| 15 | 1.168 | d15 | air |  |
| 16 | 1.855 | 0.51 | 1.496999 / 81.6 | element 9, asphere |
| 17 | -4.945 | d17 | air |  |
| 18 | infinity | 0.44 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.18 | 1.55232 / 63.4 |  |
| 20 | infinity | 0.21 | 1.55671 / 58.6 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -6.01551 | -2.81172E-01 | -1.11985E-01 | 9.87701E-01 | -1.74141E-01 | -2.23489E+00 |
| 12 | -1.60892 | 3.17184E-02 | 4.34082E-04 | -2.48323E-03 | -1.8695E-04 | 0 |
| 13 | 5.90854 | 3.42485E-03 | 1.32589E-02 | -1.36387E-02 | 4.3338E-03 | 0 |
| 16 | -9.54777 | 1.36056E-01 | -1.00685E-01 | -1.90478E-02 | 1.23168E-01 | -7.8085E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 5.87 | mm | 0.0235 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.0387 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
