# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-8
- source: US7206143B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.6049 | 0.8143 | 1.52542 / 55.7 | element 1, asphere |
| 2 | -3.0451 | 0.2 | air |  |
| 3 | infinity | 0.15 | air | stop |
| 4 | -17.4641 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 3.4233 | 0.3383 | air |  |
| 6 | -6.509 | 0.8658 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -2.2473 | 0.2 | air | asphere |
| 8 | 1.9371 | 0.9213 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6318 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.7103 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -57.1295 | -0.025251 | -0.0069876 | 0.0016384 |  |
| 4 | 0 | 0.0017795 | 0.017628 | -0.011189 |  |
| 6 | -99.1171 | 0.032617 | 0.011567 | -0.0010656 |  |
| 7 | -0.764 | 0.00029521 | 0.011174 | 0.0031097 |  |
| 8 | -4.001 | -0.012496 | -0.00021672 | 0.00094245 | -0.00015277 |
| 9 | -1.9604 | -0.035863 | 0.0065338 | -0.00052745 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
