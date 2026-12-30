# Zoom lens, 8 elements, 28.8 to 81.6 mm, f/3.4 to 8.24

- lens: US5289317A/example-7
- source: US5289317A
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 81.6
- f_number: 3.4 to 8.24
- half_field_deg: 36.9 to 14.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements with 2
aspheric surfaces. The focal length is 28.8 to 81.6 mm at f/3.4 to 8.24, with a half field of 36.9
to 14.85 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 3.4 | 36.9 | 14.81 | 11.08 | 8.176194 |
| 2 | 54.2 | not given | not given | 7.91 | 3.38 | 32.19266 |
| 3 | 81.6 | 8.24 | 14.85 | 1 | 2.5 | 49.37288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -83.96 | 1.7 | 1.7725 / 49.6 |  |
| 2 | 20.24 | 3.04 | air |  |
| 3 | 25.12 | 4.75 | 1.69895 / 30.1 |  |
| 4 | 180.77 | d4 | air |  |
| 5 | 34.03 | 3.44 | 1.51633 / 64.1 |  |
| 6 | -79.83 | 0.15 | air |  |
| 7 | 16.19 | 4.63 | 1.56384 / 60.7 |  |
| 8 | -430.5 | 0.49 | air |  |
| 9 | -49.84 | 5 | 1.84666 / 23.9 |  |
| 10 | 14.22 | 0.28 | air |  |
| 11 | 17.59 | 3.77 | 1.585 / 29.3 |  |
| 12 | -22.5 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -45.28 | 3.23 | 1.585 / 29.3 |  |
| 15 | -18.91 | 4.06 | air | asphere |
| 16 | -12.77 | 1.5 | 1.71299 / 53.8 |  |
| 17 | -540.53 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 7.57E-06 | 1.33E-08 | -3.82E-10 | -2.99E-11 |
| 15 | 0 | -9.62E-06 | -1.46E-07 | 4.57E-10 | -6.22E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | table |
| f_2 | focal length | position 2 | 54.2 | mm | 0.217 | printed | table |
| f_3 | focal length | position 3 | 81.6 | mm | 0.326 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness 3 is printed as 47.5 in example 7 and as 4.75 in example 19, which is the same lens and
  gives the middle position.
- The text of example 7 names surface 5 for both columns of aspheric terms, example 19 names
  surfaces 12 and 15, which gives a sharp picture. A4 of surface 12 is printed 7.57E-06 in example 7
  and -7.57E-06 in example 19: the plus sign is ten times sharper and is used.
- Radius 14 is printed -45.28 here and -45.22 in example 19.
- The space behind the stop also has a second value for an object at 1 m; the one for infinity is
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
