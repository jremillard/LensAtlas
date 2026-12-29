# Zoom lens, 12 elements, 29.18 to 88.82 mm, f/3.75 to 9

- lens: US6028716A/lens-table-9
- source: US6028716A
- example: Lens table 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.18 to 88.82
- f_number: 3.75 to 9
- half_field_deg: 36.55 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 3 aspheric
surfaces. The focal length is 29.18 to 88.82 mm at f/3.75 to 9, with a half field of 36.55 to 13.7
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

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29.18 | 3.75 | 36.55 | 7.6 | 5.3 | 11.94 | 4.746422 |
| 2 | 50.91 | not given | not given | 5.46 | 10.56 | 5.16 | 22.700964 |
| 3 | 88.82 | 9 | 13.7 | 2.62 | 13.45 | 0.99 | 52.71751 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -205.07 | 2.8 | 1.51633 / 64.2 | element 1 |
| 2 | -42 | 1.2 | 1.804 / 46.6 | element 2 |
| 3 | 16.58 | 2.34 | air | asphere |
| 4 | 20.25 | 4.2 | 1.84665 / 23.8 | element 3 |
| 5 | 200.06 | d5 | air |  |
| 6 | 17.29 | 0.9 | 1.84665 / 23.8 | element 4 |
| 7 | 11.68 | 5.2 | 1.48749 / 70.2 | element 5 |
| 8 | -20.58 | 0.9 | 1.84665 / 23.8 | element 6 |
| 9 | -29.72 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -24.06 | 2 | 1.80518 / 25.4 | element 7, asphere |
| 12 | -35.93 | 0.73 | air |  |
| 13 | -22.89 | 1.3 | 1.65159 / 58.5 | element 8 |
| 14 | 73.08 | 4 | 1.77249 / 49.6 | element 9 |
| 15 | -13.31 | d15 | air | asphere |
| 16 | -66.06 | 1.2 | 1.77249 / 49.6 | element 10 |
| 17 | 50.01 | 2.26 | air |  |
| 18 | 41.36 | 2.9 | 1.69894 / 30.1 | element 11 |
| 19 | 221.99 | 5.02 | air |  |
| 20 | -23.64 | 1.5 | 1.77249 / 49.6 | element 12 |
| 21 | -173.1 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.2216 | -1.254E-05 | 2.253E-08 | -5.639E-10 |
| 11 | 6.26902 | -6.294E-05 | -3.412E-07 | -9.389E-09 |
| 15 | -2.72205 | -1.51E-04 | 1.387E-07 | -3.214E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.18 | mm | 0.117 | printed | lens table of Lens table 9 in text.md |
| f_2 | focal length | position 2 | 50.91 | mm | 0.204 | printed | lens table of Lens table 9 in text.md |
| f_3 | focal length | position 3 | 88.82 | mm | 0.355 | printed | lens table of Lens table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 15: the text gives A8 as "-3.214 x 10^9"; the certificate of correction in the PDF has a
  negative exponent.
