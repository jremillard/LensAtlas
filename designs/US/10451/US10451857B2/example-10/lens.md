# Projection zoom lens, 14 elements, 12.4 to 18.5 mm, f/2.56 to 3.34

- lens: US10451857B2/example-10
- source: US10451857B2
- example: Example 10, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 12.4 to 18.5
- f_number: 2.56 to 3.34
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 4
aspheric surfaces. The focal length is 12.4 to 18.5 mm at f/2.56 to 3.34, with a half field of 43.3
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
| 1 | 12.4 | 2.56 | 43.3 | 7.9 | 10.19 | 6.98 | 1.12 | 32.099 | 1600 |
| 2 | not given | not given | not given | 9.53 | 4.66 | 4.49 | 1.91 | 37.65 | 1600 |
| 3 | 18.5 | 3.34 | not given | 9.55 | 1.76 | 0.8 | 2.74 | 43.357 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.661 | 2 | 1.8042 / 46.50 |  |
| 2 | 26.441 | 7.11 | air |  |
| 3 | -42.815 | 4 | 1.53159 / 55.70 | asphere |
| 4 | -73.861 | 3.28 | air | asphere |
| 5 | 82.087 | 2 | 1.92286 / 20.88 |  |
| 6 | 27.439 | d6 | air |  |
| 7 | 50.904 | 7.05 | 1.74077 / 27.79 |  |
| 8 | -49.701 | 0.3 | air |  |
| 9 | -170.144 | 1.5 | 1.497 / 81.55 |  |
| 10 | 17.939 | 6.31 | air |  |
| 11 | -55.923 | 5.66 | 1.64769 / 33.79 |  |
| 12 | -15.786 | 1.8 | 1.7725 / 49.60 |  |
| 13 | -207.884 | d13 | air |  |
| 14 | 64.599 | 4.88 | 1.72 / 46.02 |  |
| 15 | -147.036 | d15 | air |  |
| 16 | 30.23 | 3.19 | 1.6935 / 53.21 |  |
| 17 | 69.717 | 9.82 | air |  |
| 18 | 18.812 | 4.09 | 1.497 / 81.55 |  |
| 19 | -156.901 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 335.907 | 1.5 | 1.834 / 37.35 |  |
| 22 | 10.976 | 4.44 | 1.48749 / 70.44 |  |
| 23 | -269.004 | 2.71 | air |  |
| 24 | -13.961 | 1.6 | 1.8061 / 40.93 |  |
| 25 | -21.675 | 0.3 | air |  |
| 26 | 78.896 | 4.41 | 1.497 / 81.61 | asphere |
| 27 | -17.491 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5374E-05 | -1.634E-07 | 2.4362E-10 | -2.3225E-14 | -4.7486E-16 | 6.2305E-19 | -2.8932E-22 |
| 4 | 0 | 7.8094E-05 | -7.5457E-08 | -1.4355E-10 | 6.7055E-13 | 6.1644E-16 | -5.9963E-18 | 6.7931E-21 |
| 26 | 0 | -2.5032E-06 | -2.7651E-08 | 1.2366E-09 | -4.6825E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.7694E-05 | 6.0681E-08 | -3.1234E-10 | 3.4879E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.105 | printed | Table 100 |
| f_3 | focal length | position 3 | 18.5 | mm | 0.157 | printed | Table 100 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.669 times the focal length at position
  1; the patent prints Bf/Fw = 2.65.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
