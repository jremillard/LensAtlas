# Zoom lens, 8 elements, 28.8 to 78 mm, f/3.6 to 8.6

- lens: US5289317A/example-6
- source: US5289317A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 78
- f_number: 3.6 to 8.6
- half_field_deg: 36.9 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements with 1
aspheric surface. The focal length is 28.8 to 78 mm at f/3.6 to 8.6, with a half field of 36.9 to
15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.9 | 10.5 | 12.7 | 8.085425 |
| 2 | 53.3 | not given | not given | 5.75 | 4.09 | 33.60426 |
| 3 | 78 | 8.6 | 15.5 | 1 | 2.5 | 52.06831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.65 | 1.7 | 1.7725 / 49.6 |  |
| 2 | 18.3 | 2.65 | air |  |
| 3 | 22.2 | 4.64 | 1.68893 / 31.1 |  |
| 4 | 171.88 | d4 | air |  |
| 5 | 49.94 | 3 | 1.51633 / 64.1 |  |
| 6 | -43.75 | 0.15 | air |  |
| 7 | 14.25 | 3.08 | 1.56384 / 60.7 |  |
| 8 | 235.18 | 0.45 | air |  |
| 9 | -46.18 | 5.03 | 1.80518 / 25.4 |  |
| 10 | 15.53 | 0.31 | air |  |
| 11 | 26.56 | 3.3 | 1.6668 / 33 |  |
| 12 | -23.33 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -39.19 | 3.16 | 1.585 / 29.3 |  |
| 15 | -17.18 | 3.71 | air | asphere |
| 16 | -12.98 | 1.5 | 1.7725 / 49.6 |  |
| 17 | -146.58 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -2.34E-07 | -1.07E-07 | 1.78E-09 | -1.58E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | table |
| f_2 | focal length | position 2 | 53.3 | mm | 0.213 | printed | table |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of example 6 names surface 5 as the aspheric one, example 20, which is the same lens,
  surface 15. With the terms on surface 15 the lens is sharp, so they are given there. A4 is
  -2.34E-07 in example 6 and has no sign in example 20; the difference is not visible.
- Example 20 of the patent is the same lens and gives the middle position.
- The space behind the stop also has a second value for an object at 1 m; the one for infinity is
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
