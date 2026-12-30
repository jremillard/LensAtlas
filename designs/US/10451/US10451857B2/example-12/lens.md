# Projection zoom lens, 13 elements, 12.3 to 17.9 mm, f/2.56 to 3.34

- lens: US10451857B2/example-12
- source: US10451857B2
- example: Example 12, in text.md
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
| 1 | 12.3 | 2.56 | 43.6 | 15.25 | 14.79 | 1.56 | 0.8 | 32.045 | 1600 |
| 2 | not given | not given | not given | 17.33 | 7.38 | 2 | 0.94 | 36.788 | 1600 |
| 3 | 17.9 | 3.34 | not given | 16.62 | 2.26 | 2.37 | 1.56 | 41.529 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.324 | 4 | 1.7432 / 49.3 |  |
| 2 | 40.449 | 23.98 | air |  |
| 3 | -135.284 | 4 | 1.53159 / 55.7 | asphere |
| 4 | 54.697 | d4 | air | asphere |
| 5 | 41.315 | 1.6 | 2.0027 / 19.3 |  |
| 6 | 21.192 | 5.08 | 1.75211 / 25.0 |  |
| 7 | 34.918 | 15.97 | air |  |
| 8 | -23.248 | 2.49 | 1.7433 / 49.2 |  |
| 9 | 44.087 | 1.19 | air |  |
| 10 | 78.153 | 4.68 | 1.84666 / 23.8 |  |
| 11 | -44.19 | d11 | air |  |
| 12 | 30.739 | 4.15 | 1.738 / 32.3 |  |
| 13 | 295.716 | 7.93 | air |  |
| 14 | 18.937 | 4.74 | 1.52249 / 59.8 |  |
| 15 | -139.1 | 0.3 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -87.887 | 1.6 | 1.8061 / 33.3 |  |
| 18 | 11.428 | 5.35 | 1.497 / 81.6 |  |
| 19 | -52.339 | 1.9 | air |  |
| 20 | -21.104 | 1.6 | 1.85026 / 32.3 |  |
| 21 | -46.94 | 0.3 | air |  |
| 22 | 39.206 | 4.9 | 1.497 / 81.6 |  |
| 23 | -21.563 | d23 | air |  |
| 24 | -61.821 | 1.6 | 1.48749 / 70.4 | asphere |
| 25 | -86.236 | d25 | air | asphere |
| 26 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 27 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 15.413 | 6.8599E-05 | -1.6435E-07 | 2.2089E-10 | 1.2552E-14 | -3.9118E-16 | 4.4967E-19 | -1.6559E-22 |
| 4 | 2.4155 | 6.7062E-05 | -8.8985E-08 | -2.7935E-10 | 9.9796E-13 | 1.1059E-15 | -6.4218E-18 | 5.8455E-21 |
| 24 | 16.045 | -1.0582E-05 | 5.5748E-08 | 5.8491E-10 | 5.1475E-12 | 0 | 0 | 0 |
| 25 | -47.321 | 2.2807E-06 | 5.9153E-08 | 3.4806E-10 | 3.4453E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.105 | printed | Table 122 |
| f_3 | focal length | position 3 | 17.9 | mm | 0.152 | printed | Table 122 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.687 times the focal length at position
  1; the patent prints Bf/Fw = 2.68.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- The table was read by an AI from the text of the patent and traced before it was taken.
