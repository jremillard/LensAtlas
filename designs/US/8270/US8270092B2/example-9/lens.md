# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 1.94

- lens: US8270092B2/example-9
- source: US8270092B2
- example: Example 9, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.62 to 1.94
- half_field_deg: 25.6 to 16.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.62 to 1.94, with a half field of 25.6 to 16.3 degrees. The table gives 3 positions.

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
  F/1.62 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.62 | 25.6 | 0.929 | 1.107 | 0.086 | 0.021 | 0.01146864 | 94.025 |
| 2 | 1.42 | not given | not given | 0.398 | 0.825 | 0.428 | 0.487 | 0.01088701 | 133.72 |
| 3 | 1.6 | 1.94 | 16.3 | 0.269 | 0.663 | 0.559 | 0.645 | 0.01080479 | 150.738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.323 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | -2.337 | 0.206 | air | asphere |
| 3 | -2.44 | 0.065 | 1.713 / 53.9 |  |
| 4 | 1.57 | d4 | air |  |
| 5 | -36.751 | 0.136 | 1.7995 / 42.2 |  |
| 6 | -3.162 | 0.009 | air |  |
| 7 | 1.697 | 0.185 | 1.8061 / 40.9 |  |
| 8 | 9.81 | d8 | air |  |
| 9 | 1.449 | 0.17 | 1.6385 / 55.4 |  |
| 10 | -20.927 | d10 | air |  |
| 11 | -3.12 | 0.044 | 1.8052 / 25.4 |  |
| 12 | 1.203 | 0.082 | air |  |
| 13 | -3.521 | 0.093 | 1.7995 / 42.2 |  |
| 14 | -1.5 | 0.074 | air |  |
| 15 | -0.694 | 0.065 | 1.8052 / 25.4 |  |
| 16 | 2.532 | 0.297 | 1.6204 / 60.3 |  |
| 17 | -1.035 | 0.052 | air |  |
| 18 | 13.482 | 0.252 | 1.7552 / 27.5 |  |
| 19 | -1.541 | d19 | air |  |
| 20 | 2.887 | 0.214 | 1.6516 / 58.5 |  |
| 21 | -4.73 | 0.642 | air |  |
| 22 | infinity | 1.03 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | -31.3719 | -1.093E-01 | 5.6935E-01 | -5.1073E-01 | 1.5006E-01 | -1.6721E-02 |
| 2 | 3.9995 | 2.5235E-01 | 8.786E-02 | -2.6471E-01 | 1.1654E-01 | 2.6313E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 17 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 17 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
