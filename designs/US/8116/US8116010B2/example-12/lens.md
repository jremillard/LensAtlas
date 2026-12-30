# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-12
- source: US8116010B2
- example: Example 12, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.62 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.2 | 0.724 | 1.3 | 0.121 | 0.0001188575 |
| 2 | 1.06 | not given | not given | 0.643 | 1.241 | 0.261 | -0.0007309779 |
| 3 | 1.1 | not given | not given | 0.596 | 1.199 | 0.351 | -0.001739086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.128 | 0.208 | 1.491 / 57.6 | asphere |
| 2 | -4.022 | 0.318 | air | asphere |
| 3 | -1.922 | 0.063 | 1.4875 / 70.2 |  |
| 4 | 0.906 | d4 | air |  |
| 5 | 2.824 | 0.181 | 1.804 / 46.6 |  |
| 6 | -2.858 | 0.262 | air |  |
| 7 | infinity | d7 | air | mask |
| 8 | -4.797 | 0.262 | 1.5686 / 58.6 | asphere |
| 9 | -1.108 | d9 | air | asphere |
| 10 | -1.477 | 0.059 | 1.7552 / 27.5 |  |
| 11 | 1.425 | 0.315 | 1.5163 / 64.1 |  |
| 12 | -1.379 | 0.304 | air |  |
| 13 | 1.731 | 0.28 | 1.7205 / 34.7 |  |
| 14 | -32.455 | 0.659 | air |  |
| 15 | infinity | 1.271 | 1.5163 / 64.1 | plane plate |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -39.21328 | -1.90445E-01 | 1.62889E+00 | -1.88322E+00 | 6.97657E-01 | -6.59503E-02 | 1.2794E+00 | -8.48508E-01 | 9.25333E-01 | -4.99688E+00 | 3.10456E+00 | 1.42847E+01 | -3.93276E+01 | 4.43108E+01 | -1.86021E+01 |
| 2 | -12.0767 | -1.51977E-01 | 1.70461E+00 | 1.58531E-01 | -6.26103E+00 | 6.47516E+00 | 4.31983E+00 | -2.1889E+00 | -6.79561E+00 | 5.04435E+00 | -3.34479E+01 | 3.1479E+01 | -1.99656E+01 | 1.42427E+02 | -1.3846E+02 |
| 8 | 0 | 0 | -1.3442E-01 | 0 | -7.43531E-01 | 0 | 1.67462E+00 | 0 | -1.04339E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -5.10908E-02 | 0 | -3.8632E-01 | 0 | 1.13523E-01 | 0 | -4.13321E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 12 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 12 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
