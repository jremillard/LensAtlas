# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.55 to 3.34

- lens: US10451857B2/example-4
- source: US10451857B2
- example: Example 4, in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d20 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.55 | 42.1 | 7.07 | 14.03 | 11.32 | 1.08 | 32.097 | 1600 |
| 2 | not given | not given | not given | 9.41 | 5.91 | 10.3 | 1.91 | 37.989 | 1600 |
| 3 | 19.6 | 3.34 | not given | 9.41 | 0.8 | 8.06 | 2.87 | 44.349 | 1600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.619 | 2.3 | 1.834 / 37.3 |  |
| 2 | 26.561 | 6.97 | air |  |
| 3 | -56.434 | 4 | 1.53159 / 55.7 | asphere |
| 4 | -122.828 | 3.75 | air | asphere |
| 5 | 96.207 | 2 | 1.84666 / 23.8 |  |
| 6 | 27.03 | d6 | air |  |
| 7 | 47.758 | 7.41 | 1.74077 / 27.8 |  |
| 8 | -48.276 | 0.37 | air |  |
| 9 | -80.029 | 1.5 | 1.497 / 81.5 |  |
| 10 | 19.29 | 6.73 | air |  |
| 11 | -43.652 | 6 | 1.64769 / 33.8 |  |
| 12 | -16.964 | 1.8 | 1.7725 / 49.6 |  |
| 13 | -74.271 | d13 | air |  |
| 14 | 89.328 | 6 | 1.6935 / 53.2 |  |
| 15 | -173.557 | 0.3 | air |  |
| 16 | 37.478 | 5.7 | 1.6935 / 53.2 |  |
| 17 | 95.951 | d17 | air |  |
| 18 | 19.081 | 5.75 | 1.497 / 81.5 |  |
| 19 | -122.064 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 226.979 | 1.5 | 1.834 / 37.3 |  |
| 22 | 11.328 | 4.52 | 1.48749 / 70.4 |  |
| 23 | -146.917 | 2.69 | air |  |
| 24 | -14.356 | 1.6 | 1.8061 / 40.9 |  |
| 25 | -24.687 | 0.3 | air |  |
| 26 | 80.889 | 4.6 | 1.48749 / 70.4 | asphere |
| 27 | -16.897 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.416E-05 | -1.5267E-07 | 2.4149E-10 | -4.156E-14 | -4.4089E-16 | 7.4596E-19 | -5.3286E-22 |
| 4 | 0 | 6.942E-05 | -8.6568E-08 | -1.1318E-10 | 7.3276E-13 | 6.6358E-16 | -6.2146E-18 | 6.4916E-21 |
| 26 | 0 | 3.2161E-07 | -2.9004E-08 | 1.3655E-09 | -5.0207E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.234E-05 | 6.3343E-08 | 8.9989E-11 | 3.0536E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.111 | printed | Table 34 |
| f_3 | focal length | position 3 | 19.6 | mm | 0.167 | printed | Table 34 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints Bf in place of the distance between the last lens and the cover glass and gives
  no numbers for it. It is calculated here from the paraxial image, for the printed projection
  distance of 1600 mm. Together with the cover glass it is 2.546 times the focal length at position
  1; the patent prints Bf/Fw = 2.54.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies 40 to 90 mm in front of the display (found by ray tracing).
- Tables 13 to 14: surfaces 3 and 4 have aspheric terms but no star in the first table.
- The table was read by an AI from the text of the patent and traced before it was taken.
