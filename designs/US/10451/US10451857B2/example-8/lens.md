# Projection zoom lens, 14 elements, 14.2 to 21.1 mm, f/2.55 to 3.34

- lens: US10451857B2/example-8
- source: US10451857B2
- example: Example 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 14.2 to 21.1
- f_number: 2.55 to 3.34
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 4
aspheric surfaces. The focal length is 14.2 to 21.1 mm at f/2.55 to 3.34, with a half field of 39.6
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
| 1 | 14.2 | 2.55 | 39.6 | 6.49 | 9.97 | 8.35 | 0.86 | 32.098 | 1600 |
| 2 | not given | not given | not given | 8.61 | 3.78 | 5.82 | 1.39 | 38.097 | 1600 |
| 3 | 21.1 | 3.34 | not given | 8.85 | 0.8 | 1.68 | 1.93 | 44.375 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.39 | 2 | 1.7552 / 27.53 |  |
| 2 | 27.971 | 6.92 | air |  |
| 3 | -37.277 | 4.1 | 1.53159 / 55.70 | asphere |
| 4 | -59.504 | 5.64 | air | asphere |
| 5 | 4914.482 | 2 | 1.84666 / 23.78 |  |
| 6 | 29.546 | d6 | air |  |
| 7 | 56.614 | 7.68 | 1.74077 / 27.79 |  |
| 8 | -40.382 | 1.27 | air |  |
| 9 | -46.097 | 1.5 | 1.497 / 81.55 |  |
| 10 | 22.058 | 5.99 | air |  |
| 11 | -57.021 | 6 | 1.64769 / 33.79 |  |
| 12 | -17.121 | 1.8 | 1.7725 / 49.60 |  |
| 13 | -94.921 | d13 | air |  |
| 14 | 90.549 | 6 | 1.72 / 46.02 |  |
| 15 | -155.491 | d15 | air |  |
| 16 | 31.526 | 3.71 | 1.713 / 53.94 |  |
| 17 | 78.606 | 10.5 | air |  |
| 18 | 17.642 | 4.96 | 1.497 / 81.55 |  |
| 19 | -303.512 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 96.837 | 1.5 | 1.834 / 37.35 |  |
| 22 | 10.749 | 5.04 | 1.48749 / 70.44 |  |
| 23 | -226.938 | 2.79 | air |  |
| 24 | -15.477 | 1.6 | 1.8061 / 40.93 |  |
| 25 | -34.192 | 0.3 | air |  |
| 26 | 70.532 | 4.72 | 1.48749 / 70.44 | asphere |
| 27 | -17.501 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.10 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.4159E-05 | -1.6258E-07 | 2.396E-10 | 1.0252E-15 | -4.4487E-16 | 5.6651E-19 | -1.4016E-22 |
| 4 | 0 | 7.777E-05 | -7.6149E-08 | -1.2751E-10 | 6.9122E-13 | 8.7161E-16 | -5.2808E-18 | 5.9419E-21 |
| 26 | 0 | -2.7356E-06 | 6.8176E-08 | 1.1402E-10 | 4.3531E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.2269E-05 | 1.2531E-07 | -7.9451E-10 | 1.0073E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.121 | printed | Table 78 |
| f_3 | focal length | position 3 | 21.1 | mm | 0.179 | printed | Table 78 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.331 times the focal length at position
  1; the patent prints Bf/Fw = 2.32.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
