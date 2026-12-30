# Projection zoom lens, 15 elements, 1 to 2.1 mm

- lens: US8179606B2/example-6
- source: US8179606B2
- example: Example 6, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 15 elements with 2 aspheric surfaces. The focal length is 1 to 2.1 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d16 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.711 | 2.106 | 0.136 | 0.964 | 0.022 | 0.00167301 |
| 2 | 1.54 | not given | not given | 0.321 | 1.251 | 1.154 | 0.398 | 0.813 | -0.007727338 |
| 3 | 2.1 | not given | not given | 0.22 | 0.037 | 1.683 | 0.298 | 1.701 | -0.02253703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.219 | 0.218 | 1.491 / 57.6 | asphere |
| 2 | -2.321 | 0.046 | air | asphere |
| 3 | -46.945 | 0.094 | 1.8081 / 22.8 |  |
| 4 | 5.43 | 0.085 | 1.5163 / 64.1 |  |
| 5 | 1.37 | 0.662 | air |  |
| 6 | -2.308 | 0.078 | 1.497 / 81.5 |  |
| 7 | 4.137 | d7 | air |  |
| 8 | 5.744 | 0.343 | 1.5955 / 39.2 |  |
| 9 | -4.007 | 0.01 | air |  |
| 10 | 4.983 | 0.21 | 1.6727 / 32.1 |  |
| 11 | -23.364 | d11 | air |  |
| 12 | 2.663 | 0.177 | 1.5673 / 42.8 |  |
| 13 | -3.372 | 0.057 | 1.8052 / 25.4 |  |
| 14 | -6.761 | d14 | air |  |
| 15 | -2.6 | 0.052 | 1.5481 / 45.8 |  |
| 16 | 3.057 | d16 | air |  |
| 17 | 6.293 | 0.059 | 1.804 / 46.6 |  |
| 18 | 1.385 | 0.377 | 1.497 / 81.5 |  |
| 19 | -1.381 | 0.044 | air |  |
| 20 | -1.101 | 0.07 | 1.834 / 37.2 |  |
| 21 | -31.62 | 0.315 | 1.497 / 81.5 |  |
| 22 | -1.476 | 0.009 | air |  |
| 23 | 7.767 | 0.434 | 1.497 / 81.5 |  |
| 24 | -1.67 | d24 | air |  |
| 25 | 6.995 | 0.147 | 1.8052 / 25.4 |  |
| 26 | -24.648 | 1.732 | air |  |
| 27 | infinity | 1.69 | 1.5163 / 64.1 | plane plate |
| 28 | infinity | d28 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.24655 | -2.34447E-02 | 3.99734E-01 | -2.35035E-01 | -3.8679E-02 | 7.89696E-02 | 1.73114E-03 | -1.87743E-02 | -3.89326E-03 | 8.13871E-03 | -1.90757E-03 |
| 2 | -5.07447 | -1.93169E-02 | 3.05063E-01 | -2.17535E-01 | 1.49264E-02 | 2.06471E-02 | 3.49502E-03 | -3.57396E-03 | -1.61202E-03 | 2.85838E-03 | -1.05097E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 11 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 11 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
