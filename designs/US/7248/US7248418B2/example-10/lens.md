# Zoom lens, 6 elements, 5.92 to 11.84 mm, f/2.83 to 5

- lens: US7248418B2/example-10
- source: US7248418B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.92 to 11.84
- f_number: 2.83 to 5
- half_field_deg: 26.9 to 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 6 elements and 4 aspheric surfaces. The focal length is 5.92 to 11.84 mm
at f/2.83 to 5, with a half field of 26.9 to 14.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.92 | 2.83 | 26.9 | 5.75 | 3.51 | 1 | 0.595488 |
| 2 | 8.28 | not given | not given | 3.85 | 1.68 | 4.72 | 0.607806 |
| 3 | 11.84 | 5 | 14.2 | 0.48 | 0.48 | 9.3 | 0.58231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.901 | 0.8 | 1.696797 / 55.5 | element 1 |
| 2 | 6.887 | 2.5 | air |  |
| 3 | infinity | 8.5 | 1.49171 / 57.4 |  |
| 4 | infinity | 1 | 1.49171 / 57.4 | element 2 |
| 5 | -47.696 | d5 | air | asphere |
| 6 | infinity | 0.7 | air | stop |
| 7 | 390.05 | 1.7 | 1.49171 / 57.4 | element 3, asphere |
| 8 | -4.718 | 0.15 | air |  |
| 9 | 13.728 | 3 | 1.84666 / 23.8 | element 4 |
| 10 | 6.445 | 0.2 | air |  |
| 11 | -28.965 | 1.8 | 1.49171 / 57.4 | element 5 |
| 12 | -3.873 | d12 | air | asphere |
| 13 | 62.333 | 0.8 | 1.58306 / 30.2 | element 6 |
| 14 | 4.834 | d14 | air | asphere |
| 15 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -268.908 | -3.87119E-04 | 1.06059E-04 | -1.02065E-05 | 4.31045E-07 |
| 7 | -755840 | -3.18389E-03 | -1.19637E-04 | -4.73134E-05 | 1.19132E-05 |
| 12 | 0.0838632 | 1.68911E-03 | -3.04922E-04 | -1.10847E-05 | 8.92638E-06 |
| 14 | 1.89274 | -3.63853E-03 | 1.34005E-04 | -1.45233E-05 | -5.43804E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.92 | mm | 0.0237 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 8.28 | mm | 0.0331 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 11.84 | mm | 0.0474 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
