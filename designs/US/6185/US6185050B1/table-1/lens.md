# Zoom lens, 7 elements, 21.86 to 56.02 mm, f/5 to 10.09

- lens: US6185050B1/table-1
- source: US6185050B1
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.86 to 56.02
- f_number: 5 to 10.09
- half_field_deg: 37.65 to 17.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 7
elements and 4 aspheric surfaces. The focal length is 21.86 to 56.02 mm at f/5 to 10.09, with a half
field of 37.65 to 17.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 21.86 | 5 | 37.645 | 8.8 | 3.726402 |
| 2 | 35.16 | not given | not given | 4.83 | 15.018291 |
| 3 | 56.02 | 10.09 | 17.08 | 2.4 | 32.739038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 60.623 | 0.5 | air |  |
| 3 | 34.376 | 1.2 | 1.583 / 30 | element 2, asphere |
| 4 | 35.015 | 3.4 | air | asphere |
| 5 | -41.798 | 0.6 | 1.834 / 37.2 | element 3 |
| 6 | 17.319 | 2.1 | 1.58144 / 40.7 | element 4 |
| 7 | -17.407 | 0.2 | air |  |
| 8 | 39.615 | 2.6 | 1.51633 / 64.1 | element 5 |
| 9 | -9.959 | d9 | air |  |
| 10 | 97.625 | 1.7 | 1.583 / 30 | element 6, asphere |
| 11 | 58.748 | 5.65 | air | asphere |
| 12 | -7.817 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | -25.201 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.41682 | -2.15469E-04 | -3.38084E-06 | -5.67767E-08 | -1.90293E-11 | 0 |
| 4 | 1.2277 | 1.49718E-04 | 1.58088E-06 | -6.22027E-08 | 2.57354E-09 | 0 |
| 10 | -7.57405 | 1.49179E-04 | -8.45179E-07 | 1.42341E-07 | -4.16982E-09 | 6.14528E-11 |
| 11 | -5.00383 | 2.91217E-04 | -1.35441E-05 | 5.91198E-07 | -1.40109E-08 | 1.47158E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.86 | mm | 0.0874 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.72 | mm | 0.0149 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 35.16 | mm | 0.141 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.72 | mm | 0.0176 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 56.02 | mm | 0.224 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.72 | mm | 0.028 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 15.0183),
  `bf_3` (calculated 32.739). The patent means something else, or the number was misread.
