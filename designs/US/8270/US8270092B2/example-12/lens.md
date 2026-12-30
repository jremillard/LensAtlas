# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.7 to 2.08

- lens: US8270092B2/example-12
- source: US8270092B2
- example: Example 12, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.7 to 2.08
- half_field_deg: 28.4 to 18.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.7 to 2.08, with a half field of 28.4 to 18.3 degrees. The table gives 3 positions.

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
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 28.4 | 1.072 | 1.158 | 0.102 | 0.025 | -0.0001399766 | 93.529 |
| 2 | 1.42 | not given | not given | 0.556 | 0.626 | 0.669 | 0.499 | -0.0003508992 | 132.791 |
| 3 | 1.6 | 2.08 | 18.3 | 0.433 | 0.356 | 0.871 | 0.686 | 0.001957251 | 149.607 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.997 | 0.215 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.427 | air | asphere |
| 3 | -2.475 | 0.077 | 1.6584 / 50.9 |  |
| 4 | 1.534 | d4 | air |  |
| 5 | -31.107 | 0.146 | 1.8061 / 40.9 |  |
| 6 | -3.378 | 0.005 | air |  |
| 7 | 1.824 | 0.188 | 1.834 / 37.2 |  |
| 8 | 9.275 | d8 | air |  |
| 9 | 1.862 | 0.168 | 1.4875 / 70.2 |  |
| 10 | -18.007 | d10 | air |  |
| 11 | -2.205 | 0.051 | 1.8467 / 23.8 |  |
| 12 | 1.72 | 0.064 | air |  |
| 13 | -6.473 | 0.131 | 1.8 / 29.8 |  |
| 14 | -1.328 | 0.054 | air |  |
| 15 | -0.833 | 0.077 | 1.8052 / 25.4 |  |
| 16 | 2.356 | 0.324 | 1.6204 / 60.3 |  |
| 17 | -1.243 | 0.071 | air |  |
| 18 | 7.37 | 0.301 | 1.7174 / 29.5 |  |
| 19 | -1.76 | d19 | air |  |
| 20 | 3.35 | 0.242 | 1.6031 / 60.6 |  |
| 21 | -4.885 | 0.624 | air |  |
| 22 | infinity | 1.344 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -81.0002 | 1.8771E-01 | -1.307E-01 | 9.1879E-02 | -2.3983E-02 |
| 2 | 0 | 1.6012E-01 | -1.6976E-01 | 1.3718E-01 | -5.6545E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 23 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 23 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 23 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
