# Projection zoom lens, 14 elements, 1 to 2.1 mm

- lens: US8179606B2/example-8
- source: US8179606B2
- example: Example 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 14 elements with 2 aspheric surfaces. The focal length is 1 to 2.1 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.797 | 2.197 | 0.139 | 0.913 | 0.023 | -0.007078029 |
| 2 | 1.54 | not given | not given | 0.371 | 1.251 | 1.253 | 0.427 | 0.765 | -0.01687238 |
| 3 | 2.1 | not given | not given | 0.266 | 0.037 | 1.81 | 0.307 | 1.648 | -0.0319522 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.331 | 0.217 | 1.491 / 57.6 | asphere |
| 2 | -2.393 | 0.07 | air | asphere |
| 3 | -21.642 | 0.094 | 1.67 / 39.3 |  |
| 4 | 1.475 | 0.593 | air |  |
| 5 | -2.806 | 0.078 | 1.497 / 81.5 |  |
| 6 | 4.424 | d6 | air |  |
| 7 | 5.854 | 0.336 | 1.5955 / 39.2 |  |
| 8 | -4.735 | 0.01 | air |  |
| 9 | 4.564 | 0.235 | 1.6129 / 37.0 |  |
| 10 | -17.461 | d10 | air |  |
| 11 | 2.801 | 0.194 | 1.5814 / 40.7 |  |
| 12 | -3.136 | 0.057 | 1.8052 / 25.4 |  |
| 13 | -6.766 | d13 | air |  |
| 14 | -2.438 | 0.052 | 1.5163 / 64.1 |  |
| 15 | 3.149 | d15 | air |  |
| 16 | 8.201 | 0.059 | 1.834 / 37.2 |  |
| 17 | 1.417 | 0.375 | 1.497 / 81.5 |  |
| 18 | -1.381 | 0.046 | air |  |
| 19 | -1.091 | 0.07 | 1.834 / 37.2 |  |
| 20 | -7.507 | 0.293 | 1.497 / 81.5 |  |
| 21 | -1.458 | 0.009 | air |  |
| 22 | 7.433 | 0.422 | 1.497 / 81.5 |  |
| 23 | -1.702 | d23 | air |  |
| 24 | 8.719 | 0.147 | 1.8052 / 25.4 |  |
| 25 | -13.028 | 1.74 | air |  |
| 26 | infinity | 1.69 | 1.5163 / 64.1 | plane plate |
| 27 | infinity | d27 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.40873 | -3.28408E-02 | 4.18965E-01 | -2.48854E-01 | -4.04159E-02 | 8.41761E-02 | 8.78623E-04 | -1.99736E-02 | -3.6084E-03 | 8.69305E-03 | -2.06312E-03 |
| 2 | -3.62835 | -2.83673E-02 | 3.48898E-01 | -2.38443E-01 | 1.12074E-02 | 2.07016E-02 | 5.02088E-03 | -2.2592E-03 | -1.19316E-03 | 2.65751E-03 | -1.33643E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 15 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 15 |
| f_3 | focal length | position 3 | 2.1 | mm | 0.0084 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
