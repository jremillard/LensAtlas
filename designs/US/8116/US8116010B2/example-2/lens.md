# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-2
- source: US8116010B2
- example: Example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.7 | 1.081 | 0.092 | -0.0003501908 |
| 2 | 1.06 | not given | not given | 0.945 | 0.176 | -0.001048528 |
| 3 | 1.1 | not given | not given | 0.862 | 0.232 | -0.00109773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.479 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | -2.528 | 0.258 | air | asphere |
| 3 | -2.495 | 0.084 | 1.5163 / 64.1 |  |
| 4 | 0.919 | d4 | air |  |
| 5 | infinity | 0.315 | air | mask |
| 6 | 3.673 | 0.158 | 1.7725 / 49.6 |  |
| 7 | -3.574 | 0.486 | air |  |
| 8 | infinity | 1.054 | air | mask |
| 9 | 8.941 | 0.29 | 1.5686 / 58.6 | asphere |
| 10 | -1.391 | d10 | air | asphere |
| 11 | -1.568 | 0.067 | 1.8052 / 25.4 |  |
| 12 | 8.606 | 0.037 | air |  |
| 13 | -18.733 | 0.315 | 1.4875 / 70.2 |  |
| 14 | -1.533 | 0.237 | air |  |
| 15 | 1.96 | 0.234 | 1.5891 / 61.1 |  |
| 16 | infinity | 0.705 | air |  |
| 17 | infinity | 1.363 | 1.5163 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.179 | -3.22821E-01 | 2.32736E+00 | -3.02198E+00 | 1.04087E+00 | 8.89654E-01 | 1.18609E+00 | -1.6882E+00 | 2.25705E-01 | -4.56955E+00 | 4.40029E+00 | 1.48691E+01 | -3.91562E+01 | 3.94074E+01 | -1.50538E+01 |
| 2 | 4.27549 | -2.98407E-01 | 2.04736E+00 | -1.16079E+00 | -4.7099E+00 | 7.31615E+00 | 3.06011E+00 | -5.53551E+00 | -8.57346E+00 | 1.06323E+01 | -1.78951E+01 | 3.93643E+01 | -4.94291E+01 | 6.45666E+01 | -4.22588E+01 |
| 9 | 0 | 0 | -2.72295E-02 | 0 | -9.71849E-02 | 0 | 1.7745E-01 | 0 | -9.29171E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 4.12943E-02 | 0 | -4.95121E-02 | 0 | 7.98072E-02 | 0 | -7.11639E-01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
