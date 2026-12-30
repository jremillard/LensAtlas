# Projection zoom lens, 11 elements, 1 to 1.8 mm, f/1.71 to 2.16

- lens: US8270092B2/example-3
- source: US8270092B2
- example: Example 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.8
- f_number: 1.71 to 2.16
- half_field_deg: 32.7 to 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.8 mm at
f/1.71 to 2.16, with a half field of 32.7 to 19.3 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.71 | 32.7 | 1.717 | 1.884 | 0.147 | 0.028 | -0.0009794785 | 93.037 |
| 2 | 1.48 | not given | not given | 0.837 | 1.482 | 0.809 | 0.642 | -0.001317005 | 137.668 |
| 3 | 1.8 | 2.16 | 19.3 | 0.569 | 1.015 | 1.15 | 1.032 | -0.0009322881 | 167.417 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.016 | 0.246 | 1.491 / 57.6 | asphere |
| 2 | 6.733 | 0.669 | air | asphere |
| 3 | -3.41 | 0.088 | 1.6385 / 55.4 |  |
| 4 | 1.752 | d4 | air |  |
| 5 | -40.517 | 0.262 | 1.834 / 37.2 |  |
| 6 | -4.884 | 0.006 | air |  |
| 7 | 2.525 | 0.24 | 1.7995 / 42.2 |  |
| 8 | 10.936 | d8 | air |  |
| 9 | 2.141 | 0.231 | 1.5638 / 60.7 |  |
| 10 | -13.559 | d10 | air |  |
| 11 | -3.458 | 0.059 | 1.8052 / 25.4 |  |
| 12 | 1.914 | 0.066 | air |  |
| 13 | 131.663 | 0.155 | 1.744 / 44.8 |  |
| 14 | -1.96 | 0.074 | air |  |
| 15 | -1.041 | 0.088 | 1.8052 / 25.4 |  |
| 16 | 3.137 | 0.441 | 1.6031 / 60.6 |  |
| 17 | -1.522 | 0.058 | air |  |
| 18 | 9.374 | 0.306 | 1.8052 / 25.4 |  |
| 19 | -2.645 | d19 | air |  |
| 20 | 4.899 | 0.296 | 1.5638 / 60.7 |  |
| 21 | -3.965 | 0.714 | air |  |
| 22 | infinity | 1.539 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -78.5909 | 8.9799E-02 | -3.2867E-02 | 9.9245E-03 | -1.1292E-03 |
| 2 | -81 | 1.0212E-01 | -5.4693E-02 | 1.6013E-02 | -2.9719E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.48 | mm | 0.00592 | printed | Table 5 |
| f_3 | focal length | position 3 | 1.8 | mm | 0.0072 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
