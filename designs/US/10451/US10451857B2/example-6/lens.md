# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.58 to 3.24

- lens: US10451857B2/example-6
- source: US10451857B2
- example: Example 6, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.58 to 3.24
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 4
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.58 to 3.24, with a half field of 42.1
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
| 1 | 13 | 2.58 | 42.1 | 6.94 | 8.77 | 5.94 | 1.63 | 32.027 | 1600 |
| 2 | not given | not given | not given | 7.75 | 3.46 | 3.75 | 2.71 | 37.589 | 1600 |
| 3 | 19.6 | 3.24 | not given | 6.42 | 0.87 | 0.8 | 3.77 | 43.362 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.101 | 2.3 | 1.84666 / 23.8 |  |
| 2 | 26.644 | 6.57 | air |  |
| 3 | -63.36 | 4 | 1.53159 / 55.7 | asphere |
| 4 | -159.546 | 4.07 | air | asphere |
| 5 | 87.28 | 2 | 1.8 / 29.8 |  |
| 6 | 25.379 | d6 | air |  |
| 7 | 56.387 | 6.04 | 1.84666 / 23.8 |  |
| 8 | -61.866 | 0.42 | air |  |
| 9 | 709.69 | 1.73 | 1.59282 / 68.6 |  |
| 10 | 16.806 | 6.76 | air |  |
| 11 | -36.026 | 4.75 | 1.64769 / 33.8 |  |
| 12 | -15.954 | 2.68 | 1.7432 / 49.3 |  |
| 13 | -89.316 | d13 | air |  |
| 14 | 50.994 | 6 | 1.744 / 44.8 |  |
| 15 | -568.983 | d15 | air |  |
| 16 | 30.458 | 3.72 | 1.59282 / 68.6 |  |
| 17 | 235.776 | 9.57 | air |  |
| 18 | 24.379 | 3.92 | 1.497 / 81.5 |  |
| 19 | -74.932 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -56.659 | 1.6 | 1.834 / 37.3 |  |
| 22 | 12.444 | 4.25 | 1.48749 / 70.4 |  |
| 23 | -86.589 | 1.45 | air |  |
| 24 | -78.006 | 2.04 | 1.58913 / 61.2 | asphere |
| 25 | -201.757 | 1.25 | air | asphere |
| 26 | 91.864 | 6 | 1.497 / 81.5 |  |
| 27 | -19.104 | d27 | air |  |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.1278E-05 | -1.3779E-07 | 2.1969E-10 | -8.1224E-14 | -3.562E-16 | 8.9636E-19 | -8.2594E-22 |
| 4 | 0 | 6.8878E-05 | -7.0317E-08 | -1.0845E-10 | 6.0146E-13 | 4.0237E-16 | -3.7571E-18 | 2.8327E-21 |
| 24 | -24.99980522 | -1.4278E-04 | -8.3692E-08 | -1.9649E-10 | -2.5088E-11 | 0 | 0 | 0 |
| 25 | 24.99841672 | -1.0001E-04 | 2.5181E-25 | -2.9106E-27 | -9.2147E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.111 | printed | Table 56 |
| f_3 | focal length | position 3 | 19.6 | mm | 0.167 | printed | Table 56 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.541 times the focal length at position
  1; the patent prints Bf/Fw = 2.54.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
