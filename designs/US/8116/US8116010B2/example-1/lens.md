# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-1
- source: US8116010B2
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.2
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.2 behind surface 6, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.4 | 0.93 | 0.103 | 0.0004178997 |
| 2 | 1.06 | not given | not given | 0.819 | 0.174 | -0.0009967083 |
| 3 | 1.1 | not given | not given | 0.752 | 0.221 | -0.00180487 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.106 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | 30.76 | 0.278 | air | asphere |
| 3 | -2.202 | 0.063 | 1.4875 / 70.2 |  |
| 4 | 0.888 | d4 | air |  |
| 5 | 2.572 | 0.156 | 1.7725 / 49.6 |  |
| 6 | -3.37 | 1.283 | air |  |
| 7 | 4.54 | 0.288 | 1.5686 / 58.6 | asphere |
| 8 | -1.185 | d8 | air | asphere |
| 9 | -1.236 | 0.06 | 1.7283 / 28.5 |  |
| 10 | 1.775 | 0.096 | air |  |
| 11 | -7.455 | 0.314 | 1.4875 / 70.2 |  |
| 12 | -1.394 | 0.128 | air |  |
| 13 | 2.743 | 0.384 | 1.5891 / 61.1 |  |
| 14 | -1.663 | 0.754 | air |  |
| 15 | infinity | 1.271 | 1.5163 / 64.1 | plane plate |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -90.88597 | -1.9844E-01 | 1.6695E+00 | -2.03244E+00 | 7.88764E-01 | 8.20585E-02 | 1.2571E+00 | -9.57031E-01 | 7.69363E-01 | -5.15647E+00 | 3.24531E+00 | 1.45512E+01 | -3.88462E+01 | 4.50215E+01 | -1.9978E+01 |
| 2 | -91 | -1.48683E-01 | 1.24236E+00 | 6.15708E-01 | -6.08819E+00 | 6.43267E+00 | 4.01466E+00 | -2.82505E+00 | -7.4415E+00 | 5.22005E+00 | -3.17946E+01 | 3.49642E+01 | -1.69255E+01 | 1.41498E+02 | -1.50036E+02 |
| 7 | 0 | 0 | -1.10652E-01 | 0 | -8.86733E-01 | 0 | 3.19345E+00 | 0 | -1.43777E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 1.28963E-02 | 0 | -5.92912E-01 | 0 | 1.20064E+00 | 0 | -7.41409E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
