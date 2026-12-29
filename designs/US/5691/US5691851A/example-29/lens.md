# Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.3 to 9

- lens: US5691851A/example-29
- source: US5691851A
- example: Example 29, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.9
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.9 mm at f/4.3 to 9, with a half field of 36.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 1.64 | 12.14 | 2.84 | 7.97 | 8.24568 |
| 2 | 54.17 | not given | not given | 2.31 | 7.86 | 5.39 | 3.28 | 26.889186 |
| 3 | 101.9 | 9 | 12 | 1.61 | 0.86 | 10.1 | 0.79 | 53.303017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1305.921 | 2.5 | 1.620041 / 36.3 | element 1 |
| 2 | -60.453 | d2 | air |  |
| 3 | -34.199 | 1.2 | 1.772499 / 49.6 | element 2 |
| 4 | 34.454 | 2.5 | 1.84666 / 23.8 | element 3 |
| 5 | 135.863 | d5 | air |  |
| 6 | 18.596 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 12.708 | 3.7 | 1.48749 / 70.2 | element 5 |
| 8 | -30.454 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -24.367 | 1 | 1.805181 / 25.4 | element 6, asphere |
| 11 | -46.096 | 0.28 | air |  |
| 12 | -27.205 | 6.16 | 1.568832 / 56.3 | element 7 |
| 13 | -11.621 | 0.3 | air |  |
| 14 | -20.149 | 2.4 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -14.006 | d15 | air |  |
| 16 | -33.298 | 2.8 | 1.761821 / 26.5 | element 9 |
| 17 | -18.088 | 0.43 | air |  |
| 18 | -30.265 | 1.3 | 1.804 / 46.6 | element 10 |
| 19 | -197.975 | 4.54 | air |  |
| 20 | -14.487 | 1.5 | 1.712995 / 53.8 | element 11 |
| 21 | 215.82 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.42453 | -1.28975E-04 | -1.15371E-06 | -1.2401E-08 |
| 14 | 1.27475 | 1.2042E-05 | 3.42533E-07 | -1.1364E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 29 in text.md |
| f_2 | focal length | position 2 | 54.17 | mm | 0.217 | printed | lens table of Example 29 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Example 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
