# Zoom lens, 11 elements, 29 to 101 mm, f/3.17 to 8.2

- lens: US5691851A/example-45
- source: US5691851A
- example: Example 45, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101
- f_number: 3.17 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 29 to 101 mm at f/3.17 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.17 | 36.75 | 10.18 | 2.2 | 2.25 | 13.6 | 7.950128 |
| 2 | 53.69 | not given | not given | 5.77 | 5.33 | 2.11 | 5.77 | 28.379001 |
| 3 | 101 | 8.2 | 12.1 | 0.92 | 8.26 | 0.72 | 1.2 | 62.400552 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -157.56 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 19.49 | 2.61 | air |  |
| 3 | 23.29 | 2.9 | 1.80518 / 25.4 | element 2 |
| 4 | 63.37 | d4 | air |  |
| 5 | 34.06 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 15.39 | 3.3 | 1.48749 / 70.2 | element 4 |
| 7 | -769.72 | 0.2 | air |  |
| 8 | 19.03 | 3.2 | 1.48749 / 70.2 | element 5 |
| 9 | -49.38 | d9 | air |  |
| 10 | -22.32 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 21.42 | 2.1 | 1.68893 / 31.1 | element 7 |
| 12 | -65.35 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 67.74 | 1.1 | 1.84665 / 23.8 | element 8 |
| 15 | 29.22 | 3.9 | 1.58312 / 59.4 | element 9 |
| 16 | -19.25 | d16 | air | asphere |
| 17 | -57.44 | 2.2 | 1.80518 / 25.4 | element 10 |
| 18 | -33.31 | 5.04 | air |  |
| 19 | -16.26 | 1.5 | 1.77249 / 49.6 | element 11 |
| 20 | 131.42 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0 | 3.123E-05 | 4.838E-08 |
| 20 | 0 | -1.536E-05 | 1.069E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 45 in text.md |
| f_2 | focal length | position 2 | 53.69 | mm | 0.215 | printed | lens table of Example 45 in text.md |
| f_3 | focal length | position 3 | 101 | mm | 0.404 | printed | lens table of Example 45 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
