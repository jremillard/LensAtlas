# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.66 to 2.14

- lens: US8270092B2/example-6
- source: US8270092B2
- example: Example 6, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.66 to 2.14
- half_field_deg: 29.9 to 19.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.66 to 2.14, with a half field of 29.9 to 19.4 degrees. The table gives 3 positions.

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
  F/1.66 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 | d23 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 29.9 | 1.38 | 1.372 | 0.23 | 0.026 | 0.01042677 | 93.727 |
| 2 | 1.4 | not given | not given | 0.766 | 0.977 | 0.713 | 0.551 | 0.0110451 | 93.727 |
| 3 | 1.6 | 2.14 | 19.4 | 0.594 | 0.707 | 0.925 | 0.781 | 0.01127936 | 93.727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.192 | 0.205 | 1.491 / 57.6 | asphere |
| 2 | 14.431 | 0.467 | air | asphere |
| 3 | -2.944 | 0.084 | 1.5163 / 64.1 |  |
| 4 | 1.614 | d4 | air |  |
| 5 | 43.313 | 0.179 | 1.834 / 37.2 |  |
| 6 | -4.544 | 0.017 | air |  |
| 7 | 2.075 | 0.232 | 1.6968 / 55.5 |  |
| 8 | 11.271 | d8 | air |  |
| 9 | 1.84 | 0.227 | 1.4875 / 70.2 |  |
| 10 | -10.62 | d10 | air |  |
| 11 | -3.439 | 0.055 | 1.8467 / 23.8 |  |
| 12 | 1.655 | 0.065 | air |  |
| 13 | 11.046 | 0.19 | 1.834 / 37.2 |  |
| 14 | -2.172 | 0.093 | air |  |
| 15 | -0.912 | 0.067 | 1.8052 / 25.4 |  |
| 16 | 3.963 | 0.35 | 1.5163 / 64.1 |  |
| 17 | -1.215 | 0.021 | air |  |
| 18 | 18.336 | 0.268 | 1.8052 / 25.4 |  |
| 19 | -1.995 | d19 | air |  |
| 20 | 3.581 | 0.276 | 1.5163 / 64.1 |  |
| 21 | -3.348 | 0.594 | air |  |
| 22 | infinity | 1.349 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -30.9814 | 3.006E-01 | -3.6085E-02 | -3.9808E-01 | 3.2058E-01 | -6.6135E-02 | 1.0473E-01 | -7.1731E-02 | -2.6076E-01 | 4.6224E-01 | -2.9164E-01 | 6.6945E-02 |
| 2 | -62.5069 | 4.6125E-01 | -4.4373E-01 | 4.9617E-01 | -7.1886E-01 | 2.5903E-01 | 3.0915E-01 | -2.2879E-01 | 1.7938E-01 | -2.74E-01 | 1.6169E-01 | -3.2499E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 11 |
| f_2 | focal length | position 2 | 1.4 | mm | 0.0056 | printed | Table 11 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
