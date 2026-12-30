# Zoom lens, 8 elements, 36 to 102 mm, f/3.5 to 8.24

- lens: US5289317A/example-8
- source: US5289317A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.5 to 8.24
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements with 1
aspheric surface. The focal length is 36 to 102 mm at f/3.5 to 8.24, with a half field of 31 to 12
degrees. The table gives 3 positions.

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
| 1 | 36 | 3.5 | 31 | 15.12 | 14.4 | 10.58003 |
| 2 | 68 | not given | not given | 8.06 | 4.03 | 41.62756 |
| 3 | 102 | 8.24 | 12 | 1 | 2.5 | 63.8482 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.52 | 1.5 | 1.71299 / 53.8 |  |
| 2 | 20.98 | 1.35 | air |  |
| 3 | 23.04 | 4.2 | 1.64769 / 33.8 |  |
| 4 | 778813.68 | d4 | air |  |
| 5 | 33.41 | 2.42 | 1.51633 / 64.1 |  |
| 6 | -119.99 | 0.15 | air |  |
| 7 | 17.1 | 4.35 | 1.56384 / 60.7 |  |
| 8 | -199.64 | 0.25 | air |  |
| 9 | -65.04 | 5.05 | 1.80518 / 25.4 |  |
| 10 | 16.03 | 0.55 | air |  |
| 11 | 28.18 | 3.77 | 1.64769 / 33.8 |  |
| 12 | -34.44 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -86.76 | 3.39 | 1.585 / 29.3 |  |
| 15 | -19.83 | 3.06 | air | asphere |
| 16 | -13.97 | 1.5 | 1.71299 / 53.8 |  |
| 17 | 1037.24 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.19E-05 | -5.05E-09 | -5.95E-10 | -1.31E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Example 18 of the patent is the same lens and gives the middle position. It prints the first index
  as 1.70299 and A4 as -1.9E-05; with 1.71299 and -1.19E-05 of example 8 the focal lengths and the
  sharpness are right.
- Radius 8 is printed "=199.64" and read as -199.64, as in example 18.
- The space behind the stop also has a second value for an object at 1 m; the one for infinity is
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
