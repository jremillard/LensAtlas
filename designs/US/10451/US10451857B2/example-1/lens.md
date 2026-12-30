# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US10451857B2/example-1
- source: US10451857B2
- example: Example 1, in text.md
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

A projection zoom lens by Ricoh from the patent "Projection zoom lens". It has 14 elements with 4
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
| 1 | 13 | 2.55 | 42.1 | 6.82 | 10.8 | 7.09 | 1 | 32.098 | 1600 |
| 2 | not given | not given | not given | 9.28 | 3.98 | 4.74 | 1.7 | 38.046 | 1600 |
| 3 | 19.6 | 3.34 | not given | 9.41 | 0.85 | 0.8 | 2.41 | 44.192 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.406 | 2.3 | 1.834 / 37.35 |  |
| 2 | 26.856 | 6.95 | air |  |
| 3 | -42.177 | 4 | 1.53159 / 55.70 | asphere |
| 4 | -72.074 | 4.67 | air | asphere |
| 5 | 172.742 | 2 | 1.84666 / 23.78 |  |
| 6 | 29.498 | d6 | air |  |
| 7 | 60.448 | 6.79 | 1.74077 / 27.79 |  |
| 8 | -47.004 | 0.4 | air |  |
| 9 | -97.889 | 1.5 | 1.497 / 81.55 |  |
| 10 | 19.566 | 6.48 | air |  |
| 11 | -49.086 | 6 | 1.64769 / 33.79 |  |
| 12 | -16.57 | 1.8 | 1.7725 / 49.60 |  |
| 13 | -88.107 | d13 | air |  |
| 14 | 90.521 | 5.85 | 1.72 / 46.02 |  |
| 15 | -192.114 | d15 | air |  |
| 16 | 31.766 | 3.55 | 1.6935 / 53.21 |  |
| 17 | 92.11 | 11.32 | air |  |
| 18 | 18.225 | 4.55 | 1.497 / 81.55 |  |
| 19 | -182.965 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 145.815 | 1.5 | 1.834 / 37.35 |  |
| 22 | 11.093 | 4.6 | 1.48749 / 70.44 |  |
| 23 | -248.139 | 2.68 | air |  |
| 24 | -14.885 | 1.6 | 1.8061 / 40.93 |  |
| 25 | -28.426 | 0.3 | air |  |
| 26 | 73.512 | 4.52 | 1.48749 / 70.44 | asphere |
| 27 | -17.082 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.10 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.3242E-05 | -1.6077E-07 | 2.3526E-10 | 3.8179E-15 | -4.4307E-16 | 5.3461E-19 | -1.5575E-22 |
| 4 | 0 | 7.7677E-05 | -8.0673E-08 | -1.1834E-10 | 6.8269E-13 | 7.5274E-16 | -5.5343E-18 | 5.8313E-21 |
| 26 | 0 | -5.031E-06 | 6.134E-08 | 9.6894E-11 | 2.5985E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.1371E-05 | 1.2977E-07 | -9.0695E-10 | 8.9458E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.111 | printed | Table 1 |
| f_3 | focal length | position 3 | 19.6 | mm | 0.167 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.546 times the focal length at position
  1; the patent prints Bf/Fw = 2.54.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
