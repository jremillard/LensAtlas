# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-7
- source: US8116010B2
- example: Example 7, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.3 | 0.842 | 0.156 | 0.626 | -0.01023812 |
| 2 | 1.06 | not given | not given | 0.733 | 0.256 | 0.635 | -0.01134916 |
| 3 | 1.1 | not given | not given | 0.658 | 0.313 | 0.652 | -0.01126754 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.657 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | -2.064 | 0.283 | air | asphere |
| 3 | -3.295 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.949 | d4 | air |  |
| 5 | 1.994 | 0.194 | 1.7725 / 49.6 |  |
| 6 | -6.484 | 0.47 | air |  |
| 7 | infinity | 1.098 | air | mask |
| 8 | 153.134 | 0.132 | 1.713 / 53.9 |  |
| 9 | -1.695 | d9 | air |  |
| 10 | -1.067 | 0.057 | 1.7618 / 26.5 |  |
| 11 | 2.631 | 0.048 | air |  |
| 12 | 24.026 | 0.366 | 1.713 / 53.9 |  |
| 13 | -1.573 | 0.042 | air |  |
| 14 | 2.065 | 0.325 | 1.713 / 53.9 |  |
| 15 | -2.924 | d15 | air |  |
| 16 | infinity | 1.269 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -8.33893 | -1.21401E-01 | 1.31704E+00 | -1.28671E+00 | 1.79222E-01 | 5.07884E-02 | 6.49625E-01 | -1.99321E-01 | 2.37982E-01 | -1.43432E+00 | 6.02922E-01 | 2.80198E+00 | -6.70309E+00 | 6.93096E+00 | -2.63447E+00 |
| 2 | -0.26699 | -8.12686E-02 | 1.14489E+00 | 2.37898E-01 | -3.05651E+00 | 2.50393E+00 | 1.1934E+00 | -6.76701E-01 | -1.2345E+00 | 2.35031E+00 | -7.22918E+00 | 5.14312E+00 | -6.13899E+00 | 1.95252E+01 | -1.35714E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 7 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 7 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
