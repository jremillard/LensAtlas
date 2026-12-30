# Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 2.03

- lens: US8270092B2/example-10
- source: US8270092B2
- example: Example 10, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.6
- f_number: 1.62 to 2.03
- half_field_deg: 27 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 11 elements with 2 aspheric surfaces. The focal length is 1 to 1.6 mm at
f/1.62 to 2.03, with a half field of 27 to 17.4 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.62 | 27 | 1.125 | 1.241 | 0.158 | 0.021 | 0.01092377 | 93.554 |
| 2 | 1.42 | not given | not given | 0.498 | 1.044 | 0.472 | 0.525 | 0.01111825 | 133.084 |
| 3 | 1.6 | 2.03 | 17.4 | 0.342 | 0.902 | 0.602 | 0.691 | 0.01156673 | 150.028 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.608 | 0.197 | 1.491 / 57.6 | asphere |
| 2 | -9.417 | 0.44 | air | asphere |
| 3 | -2.252 | 0.062 | 1.5163 / 64.1 |  |
| 4 | 1.458 | d4 | air |  |
| 5 | -13.519 | 0.16 | 1.834 / 37.2 |  |
| 6 | -3.039 | 0.009 | air |  |
| 7 | 1.587 | 0.202 | 1.713 / 53.9 |  |
| 8 | 4.65 | d8 | air |  |
| 9 | 1.574 | 0.26 | 1.6385 / 55.4 |  |
| 10 | -11.321 | d10 | air |  |
| 11 | -2.112 | 0.043 | 1.8052 / 25.4 |  |
| 12 | 1.436 | 0.074 | air |  |
| 13 | -4.107 | 0.107 | 1.6968 / 55.5 |  |
| 14 | -1.254 | 0.053 | air |  |
| 15 | -0.773 | 0.065 | 1.7552 / 27.5 |  |
| 16 | 3.02 | 0.265 | 1.713 / 53.9 |  |
| 17 | -1.211 | 0.155 | air |  |
| 18 | 15.354 | 0.206 | 1.8052 / 25.4 |  |
| 19 | -2.134 | d19 | air |  |
| 20 | 2.732 | 0.289 | 1.6031 / 60.6 |  |
| 21 | -4.465 | 0.539 | air |  |
| 22 | infinity | 1.025 | 1.5163 / 64.1 | plane plate |
| 23 | infinity | d23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -45.091 | 2.2536E-01 | -1.1346E-01 | -2.1071E-02 | 4.5134E-02 | 3.7777E-02 | -9.4121E-02 | 5.2811E-02 |
| 2 | 3.6585 | 3.6042E-01 | -3.5955E-01 | 2.1647E-01 | -6.9602E-02 | -1.8838E-02 | -1.897E-02 | 3.6918E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 19 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 19 |
| f_3 | focal length | position 3 | 1.6 | mm | 0.0064 | printed | Table 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
