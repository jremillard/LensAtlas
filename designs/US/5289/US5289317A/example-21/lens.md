# Zoom lens, 8 elements, 28.8 to 68 mm, f/3.6 to 7.3

- lens: US5289317A/example-21
- source: US5289317A
- example: Example 21, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 3.6 to 7.3
- half_field_deg: 36.9 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements with 1
aspheric surface. The focal length is 28.8 to 68 mm at f/3.6 to 7.3, with a half field of 36.9 to
17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/8
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.9 | 9.2 | 8.74 | 10.87747 |
| 2 | 52.6 | not given | not given | 3.04 | 3.78 | 29.62767 |
| 3 | 68 | 7.3 | 17.65 | 1 | 2.5 | 40.64265 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.09 | 1.3 | 1.7725 / 49.6 |  |
| 2 | 18.55 | 1.08 | air |  |
| 3 | 20.14 | 4.37 | 1.68893 / 31.1 |  |
| 4 | -1228.32 | d4 | air |  |
| 5 | 27.39 | 3.83 | 1.51633 / 64.1 |  |
| 6 | -33.6 | 0.15 | air |  |
| 7 | 13.62 | 3.16 | 1.53996 / 59.4 |  |
| 8 | 224.04 | 0.55 | air |  |
| 9 | -48.09 | 3.25 | 1.84666 / 23.9 |  |
| 10 | 14.75 | 0.42 | air |  |
| 11 | 22.94 | 2.55 | 1.66693 / 31.1 |  |
| 12 | -33.04 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 99.1 | 4.16 | 1.585 / 29.3 |  |
| 15 | -21.16 | 2.92 | air | asphere |
| 16 | -12.25 | 1.3 | 1.7725 / 49.6 |  |
| 17 | 109.04 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.57E-05 | -9.48E-08 | 4.49E-11 | -1.76E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | table |
| f_2 | focal length | position 2 | 52.6 | mm | 0.21 | printed | table |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 6 is printed -36.30. With it the focal lengths are 10, 15 and 19
  percent too long. With -33.60 (two digits changed places) all three come out within 0.12 percent,
  and the light on the axis comes together three to twenty times better.
- The table was read by an AI from the text of the patent and traced before it was taken.
