# Projection zoom lens, 13 elements, 12.3 to 17.9 mm, f/2.56 to 3.34

- lens: US10451857B2/example-13
- source: US10451857B2
- example: Example 13, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 12.3 to 17.9
- f_number: 2.56 to 3.34
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 13 elements with 4
aspheric surfaces. The focal length is 12.3 to 17.9 mm at f/2.56 to 3.34, with a half field of 43.6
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

| position | focal length | F-number | half field (deg) | d4 | d11 | d16 | d23 | d25 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.3 | 2.56 | 43.6 | 17.05 | 16.68 | 1.62 | 0.8 | 32.06 | 1600 |
| 2 | not given | not given | not given | 19.19 | 8.87 | 2.01 | 1.92 | 36.224 | 1600 |
| 3 | 17.9 | 3.34 | not given | 18.8 | 3.25 | 2.49 | 2.52 | 41.063 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.916 | 3 | 1.60311 / 60.6 |  |
| 2 | 39.522 | 19.99 | air |  |
| 3 | -122.354 | 4 | 1.53159 / 55.7 | asphere |
| 4 | 55.77 | d4 | air | asphere |
| 5 | 68.2 | 1.6 | 2.0027 / 19.3 |  |
| 6 | 26.523 | 6 | 1.75211 / 25.0 |  |
| 7 | 50.03 | 13.91 | air |  |
| 8 | -24.932 | 2.28 | 1.7432 / 49.3 |  |
| 9 | 41.03 | 1.12 | air |  |
| 10 | 78.25 | 4.91 | 1.84666 / 23.8 |  |
| 11 | -43.194 | d11 | air |  |
| 12 | 30.562 | 4.16 | 1.7495 / 35.0 |  |
| 13 | 177.867 | 8.94 | air |  |
| 14 | 18.413 | 5.02 | 1.51823 / 58.9 |  |
| 15 | -97.127 | 0.3 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -74.71 | 1.6 | 1.8061 / 33.3 |  |
| 18 | 11.343 | 5.31 | 1.497 / 81.6 |  |
| 19 | -51.571 | 1.84 | air |  |
| 20 | -21.298 | 1.6 | 1.83481 / 42.7 |  |
| 21 | -69.662 | 0.3 | air |  |
| 22 | 45.119 | 4.57 | 1.497 / 81.5 |  |
| 23 | -23.833 | d23 | air |  |
| 24 | 179.539 | 2.35 | 1.48749 / 70.2 | asphere |
| 25 | -151.43 | d25 | air | asphere |
| 26 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 27 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.5116 | 6.8777E-05 | -1.6632E-07 | 2.2067E-10 | 1.2503E-14 | -3.9344E-16 | 4.4764E-19 | -1.5954E-22 |
| 4 | 3.008 | 6.8689E-05 | -8.7154E-08 | -2.828E-10 | 9.8307E-13 | 1.0928E-15 | -6.386E-18 | 5.9615E-21 |
| 24 | -294.82 | -1.1135E-05 | -4.1567E-08 | 4.801E-10 | 8.4403E-12 | 0 | 0 | 0 |
| 25 | 24.095 | 5.974E-06 | 1.7198E-09 | -2.0308E-10 | 1.0217E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.105 | printed | Table 133 |
| f_3 | focal length | position 3 | 17.9 | mm | 0.152 | printed | Table 133 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.688 times the focal length at position
  1; the patent prints Bf/Fw = 2.68.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
