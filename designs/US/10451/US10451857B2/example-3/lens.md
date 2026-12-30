# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US10451857B2/example-3
- source: US10451857B2
- example: Example 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.55 to 3.34
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 3
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.55 to 3.34, with a half field of 42.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d20 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 6.34 | 11.06 | 7.55 | 1.06 | 32.085 | 1600 |
| 2 | not given | not given | not given | 9.27 | 4.06 | 4.72 | 1.77 | 38.248 | 1600 |
| 3 | 19.6 | 3.34 | not given | 9.38 | 0.8 | 0.8 | 2.5 | 44.507 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.317 | 2.3 | 1.834 / 37.3 |  |
| 2 | 26.507 | 6.7 | air |  |
| 3 | -49.145 | 4 | 1.53159 / 55.7 | asphere |
| 4 | -93.737 | 4.2 | air | asphere |
| 5 | 107.867 | 2 | 1.84666 / 23.8 |  |
| 6 | 29.68 | d6 | air |  |
| 7 | 57.965 | 6.84 | 1.74077 / 27.8 |  |
| 8 | -49.565 | 0.3 | air |  |
| 9 | -119.866 | 1.5 | 1.497 / 81.5 |  |
| 10 | 19.136 | 6.92 | air |  |
| 11 | -41.223 | 5.43 | 1.64769 / 33.8 |  |
| 12 | -16.675 | 1.8 | 1.7725 / 49.6 |  |
| 13 | -77.854 | d13 | air |  |
| 14 | 93.718 | 6 | 1.72 / 46.0 |  |
| 15 | -145.518 | d15 | air |  |
| 16 | 30.927 | 3.5 | 1.6935 / 53.2 |  |
| 17 | 79.686 | 11.4 | air |  |
| 18 | 18.447 | 4.37 | 1.497 / 81.5 |  |
| 19 | -190.324 | 0.39 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 195.779 | 1.5 | 1.834 / 37.3 |  |
| 22 | 10.964 | 4.89 | 1.48749 / 70.4 |  |
| 23 | -97.137 | 2.66 | air |  |
| 24 | -14.751 | 1.6 | 1.8061 / 40.9 |  |
| 25 | -29.458 | 0.3 | air |  |
| 26 | 101.453 | 4.7 | 1.51633 / 64.1 |  |
| 27 | -16.829 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.0309E-05 | -1.6071E-07 | 2.4996E-10 | -4.0536E-14 | -4.3525E-16 | 7.4081E-19 | -4.8502E-22 |
| 4 | 0 | 7.484E-05 | -7.8566E-08 | -1.51E-10 | 7.6378E-13 | 8.6766E-16 | -6.2556E-18 | 6.1093E-21 |
| 27 | 0.062282 | 2.2166E-05 | 5.3239E-08 | -1.8252E-10 | -3.1594E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.111 | printed | Table 23 |
| f_3 | focal length | position 3 | 19.6 | mm | 0.167 | printed | Table 23 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.545 times the focal length at position
  1; the patent prints Bf/Fw = 2.54.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
