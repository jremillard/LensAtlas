# Zoom lens, 12 elements, 28.85 to 101.49 mm, f/3.3 to 9

- lens: US5523888A/example-9
- source: US5523888A
- example: Numerical example 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 101.49
- f_number: 3.3 to 9
- half_field_deg: 36.85 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with 3
aspheric surfaces. The focal length is 28.85 to 101.49 mm at f/3.3 to 9, with a half field of 36.85
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/9
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.85 | 3.3 | 36.85 | 7.3 | 1 | 10.18 | 6.979288 |
| 2 | 54.11 | not given | not given | 4.25 | 5.83 | 4.2 | 25.44908 |
| 3 | 101.49 | 9 | 12.05 | 0.29 | 8.72 | 0.79 | 57.11366 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.89 | 3.25 | 1.51633 / 64.2 |  |
| 2 | -26.34 | 1.2 | 1.804 / 46.6 |  |
| 3 | 16.98 | 1.21 | air | asphere |
| 4 | 18.93 | 2.5 | 1.84666 / 23.8 |  |
| 5 | 108.28 | d5 | air |  |
| 6 | 16.38 | 0.9 | 1.84666 / 23.8 |  |
| 7 | 11.85 | 4.6 | 1.48749 / 70.2 |  |
| 8 | -19.38 | 0.9 | 1.84666 / 23.8 |  |
| 9 | -25.91 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -24.61 | 2.07 | 1.80518 / 25.4 | asphere |
| 12 | -71.21 | 0.48 | air |  |
| 13 | -44.54 | 1.3 | 1.6516 / 58.5 |  |
| 14 | -317.49 | 5 | 1.7725 / 49.6 |  |
| 15 | -13.39 | d15 | air | asphere |
| 16 | -33.6 | 2.3 | 1.84666 / 23.8 |  |
| 17 | -22.01 | 0.77 | air |  |
| 18 | -25.47 | 1.3 | 1.6968 / 55.5 |  |
| 19 | -654.85 | 4.11 | air |  |
| 20 | -18.51 | 1.5 | 1.7725 / 49.6 |  |
| 21 | -202.43 | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.279 | -5.495E-06 | -1.753E-08 | 0 |
| 11 | 5.794 | -7.033E-05 | -5.377E-07 | -8.804E-09 |
| 15 | -2.657 | -1.393E-04 | 1.88E-07 | -2.909E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | lens table of numerical example 9 in text.md |
| f_2 | focal length | position 2 | 54.11 | mm | 0.216 | printed | lens table of numerical example 9 in text.md |
| f_3 | focal length | position 3 | 101.49 | mm | 0.406 | printed | lens table of numerical example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the conic constants of surfaces 11 and 15 are printed as 5.794 x 10^-1 and
  -2.657 x 10^-1. With 5.794 and -2.657, as in example 15 (5.796 and -2.660), the light comes
  together at all positions; as printed the blur on the axis is 30 times larger.
- The table of terms gives the first asphere as R3, the star in the lens table stands at R5. Traced
  with it on surface 3 the picture is several times sharper, so surface 3 is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
