# Projection zoom lens, 9 elements, 0.9956 to 1.0956 mm, f/1.7 to 1.76

- lens: US8503098B2/example-3
- source: US8503098B2
- example: Example 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.9956 to 1.0956
- f_number: 1.7 to 1.76
- half_field_deg: 28.9 to 26.65
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 9 elements with 2 aspheric surfaces. The focal length is 0.9956 to 1.0956
mm at f/1.7 to 1.76, with a half field of 28.9 to 26.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d20 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9956 | 1.7 | 28.9 | 1.3547 | 0.3503 | 0.0386 | 0.01142616 | 162.8 |
| 2 | not given | not given | not given | 1.2114 | 0.3674 | 0.1648 | 0.01121706 | 162.8 |
| 3 | 1.0956 | 1.76 | 26.65 | 1.076 | 0.3939 | 0.2736 | 0.01109185 | 162.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.526 | 0.2326 | 1.491 / 57.5 | asphere |
| 2 | 971.077 | 0.2842 | air | asphere |
| 3 | 12.147 | 0.093 | 1.51633 / 64.1 |  |
| 4 | 1.424 | d4 | air |  |
| 5 | 6.517 | 0.1696 | 1.80518 / 25.4 |  |
| 6 | 424.158 | 1.4985 | air |  |
| 7 | 1.521 | 0.2891 | 1.65844 / 50.9 |  |
| 8 | -19.429 | d8 | air |  |
| 9 | 1.498 | 0.0776 | 1.51823 / 58.9 |  |
| 10 | 0.92 | 0.6018 | air |  |
| 11 | -0.841 | 0.1008 | 1.78472 / 25.7 |  |
| 12 | 3.847 | 0.3915 | 1.497 / 81.5 |  |
| 13 | -1.134 | 0.0155 | air |  |
| 14 | 7.26 | 0.3027 | 1.67003 / 47.2 |  |
| 15 | -2.064 | d15 | air |  |
| 16 | 2.726 | 0.2473 | 1.67003 / 47.2 |  |
| 17 | -12.864 | 0.597 | air |  |
| 18 | infinity | 1.5273 | 1.518249 / 64.1 | plane plate |
| 19 | infinity | 0.1473 | 1.460075 / 67.9 | plane plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.084027E-01 | 1.752057E-01 | 2.19128E-03 | -6.653746E-02 | -2.992334E-02 | 2.807925E-02 | 1.765431E-02 | -9.175447E-03 |
| 2 | 0 | 1.18727E-01 | 1.443946E-01 | 5.533425E-02 | -2.189696E-02 | -2.685417E-02 | -2.639156E-02 | -7.914161E-03 | 3.943842E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.9956 | mm | 0.00398 | printed | Table 3 |
| f_3 | focal length | position 3 | 1.0956 | mm | 0.00438 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
