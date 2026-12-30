# Projection zoom lens, 14 elements, 13.8 to 20.5 mm, f/2.55 to 3.34

- lens: US10451857B2/example-9
- source: US10451857B2
- example: Example 9, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.8 to 20.5
- f_number: 2.55 to 3.34
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 3
aspheric surfaces. The focal length is 13.8 to 20.5 mm at f/2.55 to 3.34, with a half field of 40.4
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
| 1 | 13.8 | 2.55 | 40.4 | 6.24 | 11.23 | 7.68 | 0.97 | 32.077 | 1600 |
| 2 | not given | not given | not given | 8.79 | 4.26 | 5.53 | 1.58 | 37.998 | 1600 |
| 3 | 20.5 | 3.34 | not given | 9.13 | 0.8 | 1.8 | 2.21 | 44.138 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.867 | 2 | 1.7552 / 27.53 |  |
| 2 | 30.251 | 5.52 | air |  |
| 3 | -36.475 | 4.27 | 1.53159 / 55.70 | asphere |
| 4 | -57.69 | 6.22 | air | asphere |
| 5 | 344.426 | 2 | 1.84666 / 23.78 |  |
| 6 | 31.478 | d6 | air |  |
| 7 | 67.766 | 6.71 | 1.78472 / 25.72 |  |
| 8 | -51.452 | 1.16 | air |  |
| 9 | -141.511 | 1.5 | 1.497 / 81.61 |  |
| 10 | 19.824 | 7.19 | air |  |
| 11 | -36.834 | 6 | 1.6727 / 32.17 |  |
| 12 | -17.103 | 1.8 | 1.7725 / 49.62 |  |
| 13 | -69.964 | d13 | air |  |
| 14 | 124.592 | 6 | 1.72 / 46.02 |  |
| 15 | -124.592 | d15 | air |  |
| 16 | 30.372 | 3.78 | 1.6935 / 53.21 |  |
| 17 | 79.326 | 10.94 | air |  |
| 18 | 18.479 | 4.64 | 1.497 / 81.55 |  |
| 19 | -221.173 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 132.941 | 1.5 | 1.834 / 37.35 |  |
| 22 | 11.072 | 4.89 | 1.48749 / 70.44 |  |
| 23 | -112.557 | 2.54 | air |  |
| 24 | -15.967 | 1.75 | 1.8061 / 40.93 |  |
| 25 | -34.153 | 0.61 | air |  |
| 26 | 80.48 | 4.54 | 1.48749 / 70.44 |  |
| 27 | -18.048 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5185E-05 | -1.6323E-07 | 2.3812E-10 | 7.1995E-16 | -4.4456E-16 | 5.6391E-19 | -1.3912E-22 |
| 4 | 0 | 7.9789E-05 | -7.4696E-08 | -1.2153E-10 | 6.697E-13 | 8.6234E-16 | -5.144E-18 | 6.1909E-21 |
| 27 | 0 | 2.1623E-05 | 8.7304E-09 | 2.1191E-10 | -2.5309E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.8 | mm | 0.117 | printed | Table 89 |
| f_3 | focal length | position 3 | 20.5 | mm | 0.174 | printed | Table 89 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.397 times the focal length at position
  1; the patent prints Bf/Fw = 2.39.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The first table marks surface 27 as aspheric, the table of terms calls it S26. Only on surface 27
  do the terms give a sharp picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
