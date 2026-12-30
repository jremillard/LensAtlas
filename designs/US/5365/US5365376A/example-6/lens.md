# Zoom lens, 5 elements, 36.2 to 101.55 mm, f/4.1 to 8.8

- lens: US5365376A/example-6
- source: US5365376A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.55
- f_number: 4.1 to 8.8
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.55 mm at f/4.1 to 8.8, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 30.9 | 1 | 8.86 | 17.11 | 6.230554 |
| 2 | 64.26 | not given | not given | 0.93 | 8.93 | 6.86 | 32.152705 |
| 3 | 101.55 | 8.8 | 12 | 1.56 | 8.3 | 2.12 | 65.956383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 46.447 | d2 | air |  |
| 3 | 28.468 | 1.5 | 1.85026 / 32.3 | element 2, asphere |
| 4 | 21.758 | d4 | air |  |
| 5 | 60.136 | 6 | 1.43387 / 95.1 | element 3 |
| 6 | -13.197 | 1 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -166.8 | 3.5 | 1.54814 / 45.8 | element 4 |
| 9 | -31.753 | 4.83 | air | asphere |
| 10 | -14.455 | 1.7 | 1.6968 / 55.5 | element 5 |
| 11 | 147.439 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.15008E-05 | -2.15803E-07 | -1.37123E-09 | -5.32786E-12 |
| 6 | 0 | 3.2254E-05 | 1.10695E-07 | 0 | 0 |
| 9 | 0 | -3.64976E-05 | -5.06977E-08 | -5.04985E-10 | -1.03634E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 64.26 | mm | 0.257 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 101.55 | mm | 0.406 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
