# Projection zoom lens, 14 elements, 17.4 to 26 mm, f/2.55 to 3.33

- lens: US10451857B2/example-14
- source: US10451857B2
- example: Example 14, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.4 to 26
- f_number: 2.55 to 3.33
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 3
aspheric surfaces. The focal length is 17.4 to 26 mm at f/2.55 to 3.33, with a half field of 34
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
| 1 | 17.4 | 2.55 | 34 | 4.46 | 9.06 | 14.14 | 1.2 | 32.451 | 1600 |
| 2 | not given | not given | not given | 10.37 | 2.81 | 7.1 | 1.88 | 39.119 | 1600 |
| 3 | 26 | 3.33 | not given | 11.42 | 0.8 | 0.8 | 2.6 | 45.578 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.028 | 3 | 1.84666 / 23.78 |  |
| 2 | 24.653 | 6.07 | air |  |
| 3 | -39.725 | 4 | 1.53159 / 55.70 | asphere |
| 4 | -63.07 | 9.46 | air | asphere |
| 5 | 1247.552 | 3 | 1.84666 / 23.78 |  |
| 6 | 31.613 | d6 | air |  |
| 7 | 896.956 | 6 | 2.0027 / 19.32 |  |
| 8 | -51.018 | 1.74 | air |  |
| 9 | -59.9 | 1.6 | 1.51823 / 58.96 |  |
| 10 | 42.794 | 4.15 | air |  |
| 11 | -45.349 | 2.24 | 1.84666 / 23.78 |  |
| 12 | -40.891 | 1.6 | 1.78472 / 25.72 |  |
| 13 | -133.908 | d13 | air |  |
| 14 | 185.536 | 3.62 | 1.78472 / 25.72 |  |
| 15 | -92.303 | d15 | air |  |
| 16 | 30.73 | 4.05 | 1.6779 / 55.34 |  |
| 17 | 196.964 | 11.49 | air |  |
| 18 | 20.102 | 4.68 | 1.497 / 81.61 |  |
| 19 | infinity | 0.53 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | infinity | 1.7 | 1.834 / 37.35 |  |
| 22 | 11.904 | 5.15 | 1.497 / 81.61 |  |
| 23 | -66.242 | 2.15 | air |  |
| 24 | -19.21 | 1.97 | 1.762 / 40.10 |  |
| 25 | -40.059 | 0.51 | air |  |
| 26 | 79.94 | 4.04 | 1.48749 / 70.44 |  |
| 27 | -24.319 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.1976E-05 | -1.6912E-07 | 2.952E-10 | -3.4793E-14 | -5.7651E-16 | 8.8935E-19 | 5.168E-22 |
| 4 | 0 | 8.9736E-05 | -6.829E-08 | -8.3196E-11 | 9.9024E-13 | 9.5367E-16 | -1.1617E-17 | 3.0904E-20 |
| 27 | 0 | 9.7865E-06 | -4.2607E-09 | -2.104E-10 | -5.3707E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.4 | mm | 0.148 | printed | Table 144 |
| f_3 | focal length | position 3 | 26 | mm | 0.221 | printed | Table 144 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 1.922 times the focal length at position
  1; the patent prints Bf/Fw = 1.9.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
