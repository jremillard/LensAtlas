# Projection zoom lens, 13 elements, 1 to 1.66 mm, f/1.7 to 2.1

- lens: US8270092B2/example-15
- source: US8270092B2
- example: Example 15, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.66
- f_number: 1.7 to 2.1
- half_field_deg: 33.7 to 21.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 13 elements with 2 aspheric surfaces. The focal length is 1 to 1.66 mm at
f/1.7 to 2.1, with a half field of 33.7 to 21.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d22 | d26 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 33.7 | 1.273 | 1.503 | 0.215 | 0.034 | 3.26735e-05 | 93.359 |
| 2 | 1.4 | not given | not given | 0.652 | 0.938 | 0.864 | 0.564 | 0.0003908762 | 130.678 |
| 3 | 1.66 | 2.1 | 21.6 | 0.442 | 0.467 | 1.205 | 0.902 | -0.0004556463 | 155.021 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.296 | 0.229 | 1.491 / 57.6 | asphere |
| 2 | infinity | 0.681 | air | asphere |
| 3 | -3.958 | 0.087 | 1.6779 / 55.3 |  |
| 4 | 1.895 | d4 | air |  |
| 5 | -11.236 | 0.08 | 1.4875 / 70.2 |  |
| 6 | 3.657 | 0.093 | air |  |
| 7 | 4.985 | 0.27 | 1.834 / 37.2 |  |
| 8 | -5.318 | 0.017 | air |  |
| 9 | 2.431 | 0.222 | 1.7859 / 44.2 |  |
| 10 | 13.643 | d10 | air |  |
| 11 | 2.237 | 0.204 | 1.4875 / 70.2 |  |
| 12 | -25.261 | d12 | air |  |
| 13 | -4.249 | 0.057 | 1.8467 / 23.8 |  |
| 14 | 1.032 | 0.203 | 1.6968 / 55.5 |  |
| 15 | 2.708 | 0.063 | air |  |
| 16 | 51.1 | 0.172 | 1.834 / 37.2 |  |
| 17 | -2.121 | 0.099 | air |  |
| 18 | -1.075 | 0.068 | 1.74 / 28.3 |  |
| 19 | 3.695 | 0.394 | 1.4875 / 70.2 |  |
| 20 | -1.518 | 0.018 | air |  |
| 21 | 8.611 | 0.318 | 1.8052 / 25.4 |  |
| 22 | -2.543 | d22 | air |  |
| 23 | 6.839 | 0.253 | 1.7725 / 49.6 |  |
| 24 | -4.777 | 0.701 | air |  |
| 25 | infinity | 1.506 | 1.5163 / 64.1 | plane plate |
| 26 | infinity | d26 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.6995 | 1.9307E-01 | 2.6069E-01 | -7.074E-01 | 5.6248E-01 | -1.4807E-01 | -4.6762E-02 | 3.0053E-02 | 1.1119E-02 | -6.308E-03 | -5.545E-03 | 3.018E-03 |
| 2 | 0 | 2.4691E-01 | -9.3139E-02 | 1.6215E-01 | -4.057E-01 | 1.9941E-01 | 1.1713E-01 | -5.2635E-02 | -3.445E-02 | -1.631E-02 | 2.551E-02 | -4.207E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 29 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 29 |
| f_3 | focal length | position 3 | 1.66 | mm | 0.00664 | printed | Table 29 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
