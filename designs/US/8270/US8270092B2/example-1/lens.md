# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.71 to 2.09

- lens: US8270092B2/example-1
- source: US8270092B2
- example: Example 1, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.71 to 2.09
- half_field_deg: 28.4 to 18.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.71 to 2.09, with a half field of 28.4 to 18.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.71 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.71 | 28.4 | 1.04 | 1.196 | 0.102 | 0.025 | -0.002382182 | 93.477 |
| 2 | 1.42 | not given | not given | 0.538 | 0.624 | 0.709 | 0.483 | -0.001936403 | 132.72 |
| 3 | 1.6 | 2.09 | 18.3 | 0.421 | 0.345 | 0.921 | 0.666 | -0.001259609 | 149.526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.783 | 0.215 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.438 | air | asphere |
| 3 | -2.442 | 0.077 | 1.6584 / 50.9 |  |
| 4 | 1.557 | d4 | air |  |
| 5 | -24.079 | 0.151 | 1.8061 / 40.9 |  |
| 6 | -3.224 | 0.005 | air |  |
| 7 | 1.835 | 0.195 | 1.834 / 37.2 |  |
| 8 | 8.674 | d8 | air |  |
| 9 | 1.941 | 0.169 | 1.4875 / 70.2 |  |
| 10 | -15.221 | d10 | air |  |
| 11 | -2.269 | 0.051 | 1.8052 / 25.4 |  |
| 12 | 1.758 | 0.065 | air |  |
| 13 | -9.479 | 0.146 | 1.6385 / 55.4 |  |
| 14 | -1.284 | 0.06 | air |  |
| 15 | -0.816 | 0.077 | 1.8052 / 25.4 |  |
| 16 | 2.738 | 0.337 | 1.6516 / 58.5 |  |
| 17 | -1.23 | 0.046 | air |  |
| 18 | 10.442 | 0.269 | 1.8052 / 25.4 |  |
| 19 | -1.998 | d19 | air |  |
| 20 | 3.357 | 0.243 | 1.6031 / 60.6 |  |
| 21 | -4.731 | 0.623 | air |  |
| 22 | infinity | 1.343 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -81 | 1.8043E-01 | -1.2492E-01 | 8.935E-02 | -2.4146E-02 |
| 2 | 0 | 1.5578E-01 | -1.6356E-01 | 1.3512E-01 | -5.691E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Misprint corrected: the values A7 to A10 of surfaces 1 and 2 are printed in the wrong order (A8 of
  surface 1 is printed as 0.13512, of surface 2 as 0.08935). Example 12, a nearly equal lens, has
  them the other way round, and only then is the image sharp away from the axis.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
