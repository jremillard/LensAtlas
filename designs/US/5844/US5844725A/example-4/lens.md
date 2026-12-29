# Zoom lens, 8 elements, 28.95 to 68.1 mm, f/5.7 to 8

- lens: US5844725A/example-4
- source: US5844725A
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 68.1
- f_number: 5.7 to 8
- half_field_deg: 36.75 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 28.95 to 68.1 mm at f/5.7 to 8, with a half field of 36.75 to 17.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.95 | 5.7 | 36.75 | 11.76 | 6.510255 |
| 2 | 45.26 | not given | not given | 5.88 | 22.754772 |
| 3 | 68.1 | 8 | 17.65 | 2.37 | 45.550771 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.65 | 1.5 | 1.6727 / 32.1 | element 1 |
| 2 | 191.92 | 1.54 | air |  |
| 3 | -15.88 | 1.3 | 1.6691 / 55.4 | element 2 |
| 4 | 53.28 | 1.43 | air | asphere |
| 5 | 37.34 | 2.91 | 1.51633 / 64.2 | element 3 |
| 6 | -18.6 | 1.04 | air |  |
| 7 | 51.78 | 0.89 | 1.80518 / 25.4 | element 4 |
| 8 | 21.55 | 3.48 | 1.51633 / 64.2 | element 5 |
| 9 | -13.11 | 0.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -37.33 | 3.91 | 1.62004 / 36.3 | element 6, asphere |
| 12 | -13.01 | 1.44 | air |  |
| 13 | -11.01 | 1.2 | 1.6691 / 55.4 | element 7 |
| 14 | -18.62 | 2.2 | air |  |
| 15 | -12.65 | 1.3 | 1.7725 / 49.6 | element 8 |
| 16 | -142.63 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.428E-04 | 1.062E-06 | 0 | 0 |
| 11 | 0 | 5.096E-05 | -4.7E-08 | 6.049E-09 | 1.209E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.26 | mm | 0.181 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 68.1 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
