# Zoom lens, 6 elements, 36.2 to 101.51 mm, f/4.1 to 8.8

- lens: US5365376A/example-2
- source: US5365376A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.51
- f_number: 4.1 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.51 mm at f/4.1 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 30.9 | 1 | 8.53 | 16.84 | 6.552131 |
| 2 | 63.84 | not given | not given | 1.11 | 8.42 | 7.24 | 32.30154 |
| 3 | 101.51 | 8.8 | 12 | 1.78 | 7.75 | 2.64 | 66.979029 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.713 / 53.8 | element 1 |
| 2 | 46.14 | d2 | air |  |
| 3 | 22.158 | 1.5 | 1.85026 / 32.3 | element 2, asphere |
| 4 | 18.121 | d4 | air |  |
| 5 | 102.458 | 5 | 1.51633 / 64.2 | element 3 |
| 6 | -9.096 | 1.5 | 1.834 / 37.2 | element 4 |
| 7 | -12.188 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -57.224 | 3.5 | 1.56732 / 42.8 | element 5 |
| 10 | -25.174 | 4.86 | air | asphere |
| 11 | -13.76 | 1.7 | 1.6968 / 55.5 | element 6 |
| 12 | 620.901 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.94324E-05 | -2.31323E-07 | -1.42198E-09 | -8.95882E-12 |
| 7 | 0 | 1.08432E-05 | 3.94859E-09 | 0 | 0 |
| 10 | 0 | -3.23425E-05 | 2.25379E-08 | -1.4729E-09 | 3.38991E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 63.84 | mm | 0.255 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.51 | mm | 0.406 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
