# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-5
- source: US8116010B2
- example: Example 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.2 | 1.047 | 0.145 | -0.001103123 |
| 2 | 1.06 | not given | not given | 0.923 | 0.249 | -0.001786471 |
| 3 | 1.1 | not given | not given | 0.848 | 0.319 | -0.002794324 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.46 | 0.204 | 1.491 / 57.6 | asphere |
| 2 | -2.029 | 0.246 | air | asphere |
| 3 | -5.485 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.995 | d4 | air |  |
| 5 | 2.11 | 0.199 | 1.7725 / 49.6 |  |
| 6 | -8.757 | 0.574 | air |  |
| 7 | infinity | 1.18 | air | mask |
| 8 | 6.695 | 0.128 | 1.713 / 53.9 |  |
| 9 | -2.237 | d9 | air |  |
| 10 | -1.301 | 0.094 | 1.8052 / 25.4 |  |
| 11 | 3.167 | 0.049 | air |  |
| 12 | -19.568 | 0.366 | 1.713 / 53.9 |  |
| 13 | -1.486 | 0.167 | air |  |
| 14 | 1.728 | 0.277 | 1.713 / 53.9 |  |
| 15 | -8.69 | 0.599 | air |  |
| 16 | infinity | 1.269 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.347 | -1.37712E-01 | 1.28161E+00 | -1.27349E+00 | 3.0535E-01 | 1.42085E-02 | 5.37595E-01 | -2.55331E-01 | 2.847E-01 | -1.33861E+00 | 6.82328E-01 | 2.79358E+00 | -6.88018E+00 | 6.83997E+00 | -2.48574E+00 |
| 2 | -0.33353 | -8.49687E-02 | 1.31848E+00 | 2.82931E-01 | -3.5351E+00 | 2.60009E+00 | 1.7275E+00 | -3.49918E-01 | -1.48867E+00 | 1.65313E+00 | -7.91038E+00 | 5.23875E+00 | -5.09785E+00 | 2.09584E+01 | -1.51156E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 5 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
