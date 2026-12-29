# Zoom lens, 6 elements, 5.2 to 9.06 mm, f/2.8 to 4

- lens: US7113347B2/example-7
- source: US7113347B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.2 to 9.06
- f_number: 2.8 to 4
- half_field_deg: 32.2 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 4 aspheric surfaces. The focal length is 5.2 to 9.06 mm at f/2.8 to 4,
with a half field of 32.2 to 17.6 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 32.2 | 7.89 | 4.85 | 2.21 | 1.000915 |
| 2 | 7.7 | not given | not given | 4.6 | 9.05 | 1.2 | 1.001282 |
| 3 | 10.35 | not given | not given | 2.13 | 11.63 | 1.81 | 0.998262 |
| 4 | 6.36 | not given | not given | 6.21 | 7.15 | 1.5 | 1.003001 |
| 5 | 9.06 | 4 | 17.6 | 3.26 | 10.55 | 1.3 | 0.992124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.72 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 3.41 | 1.02 | air | asphere |
| 3 | 5.803 | 2 | 1.80518 / 25.4 | element 2 |
| 4 | 18.549 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 4.856 | 1.9 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -9.078 | 0.5 | 1.71736 / 29.5 | element 4 |
| 8 | 5.069 | 0.42 | air |  |
| 9 | 19.306 | 1.6 | 1.6968 / 55.5 | element 5 |
| 10 | -14.532 | d10 | air | asphere |
| 11 | 508.66 | 1.5 | 1.6968 / 55.5 | element 6, asphere |
| 12 | -13.714 | d12 | air |  |
| 13 | infinity | 2.7 | 1.51633 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.99993 | 1.00175E-03 | 1.62461E-05 | -3.70217E-07 |
| 6 | 0.796803 | -1.38408E-03 | -4.51331E-05 | -6.60254E-06 |
| 10 | 7.69796 | 1.06613E-03 | 7.42392E-05 | 2.58556E-06 |
| 11 | 0 | -4.51399E-04 | 2.67697E-06 | -3.21647E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 10.35 | mm | 0.0414 | printed | lens table of Example 7 in text.md |
| f_4 | focal length | position 4 | 6.36 | mm | 0.0254 | printed | lens table of Example 7 in text.md |
| f_5 | focal length | position 5 | 9.06 | mm | 0.0362 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
