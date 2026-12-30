# Zoom lens, 7 elements, 5.93 to 11.86 mm, f/2.53 to 4.9

- lens: US7248418B2/example-11
- source: US7248418B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 11.86
- f_number: 2.53 to 4.9
- half_field_deg: 26.85 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 5.93 to 11.86 mm
at f/2.53 to 4.9, with a half field of 26.85 to 14.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.53 | 26.85 | 6.03 | 2.8 | 0.5 | 0.602217 |
| 2 | 8.3 | not given | not given | 4.35 | 1.45 | 3.53 | 0.595714 |
| 3 | 11.86 | 4.9 | 14.2 | 1.01 | 0.45 | 7.86 | 0.629398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.85 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 6 | 2.5 | air |  |
| 3 | infinity | 7.5 | 1.696797 / 55.5 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.414 | 1.7 | 1.719995 / 50.2 | element 2 |
| 6 | 101.631 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 8.005 | 2 | 1.729157 / 54.7 | element 3 |
| 9 | -10.983 | 0.6 | 1.800999 / 35 | element 4 |
| 10 | 10.278 | 0.4 | air |  |
| 11 | 16.834 | 1.7 | 1.583126 / 59.4 | element 5, asphere |
| 12 | -4.797 | d12 | air | asphere |
| 13 | 200.46 | 1.5 | 1.49171 / 57.4 | element 6, asphere |
| 14 | 140.915 | 0.5 | air | asphere |
| 15 | -10.529 | 0.7 | 1.799516 / 42.2 | element 7 |
| 16 | 9.677 | d16 | air |  |
| 17 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -33.9128 | -4.24625E-03 | -6.45997E-04 | -3.1598E-05 | -9.25428E-06 |
| 12 | 1.53104 | -2.36218E-04 | -4.72887E-04 | 8.34842E-05 | -1.28464E-05 |
| 13 | -4707610 | 4.40682E-03 | -6.31844E-04 | 2.57699E-04 | -2.64686E-05 |
| 14 | -3933610 | 6.67082E-03 | -5.28202E-04 | 2.96821E-04 | -2.0824E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 11.86 | mm | 0.0474 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
