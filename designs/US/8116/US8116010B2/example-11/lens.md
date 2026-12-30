# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-11
- source: US8116010B2
- example: Example 11, in text.md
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
- Stop: 0.59 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.2 | 0.711 | 1.176 | 0.124 | -0.01186361 |
| 2 | 1.06 | not given | not given | 0.629 | 1.122 | 0.26 | -0.01271969 |
| 3 | 1.1 | not given | not given | 0.581 | 1.082 | 0.348 | -0.01355771 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.598 | 0.178 | 1.491 / 57.6 | asphere |
| 2 | 3.63 | 0.359 | air | asphere |
| 3 | -2.725 | 0.062 | 1.4875 / 70.2 |  |
| 4 | 1.022 | d4 | air |  |
| 5 | 2.851 | 0.18 | 1.7725 / 49.6 |  |
| 6 | -2.882 | 0.314 | air |  |
| 7 | infinity | d7 | air | mask |
| 8 | -3.835 | 0.286 | 1.5686 / 58.6 | asphere |
| 9 | -1.068 | d9 | air | asphere |
| 10 | -1.333 | 0.059 | 1.7283 / 28.5 |  |
| 11 | 2.287 | 0.065 | air |  |
| 12 | 14.964 | 0.314 | 1.5891 / 61.1 |  |
| 13 | -1.459 | 0.094 | air |  |
| 14 | 2.022 | 0.37 | 1.5891 / 61.1 |  |
| 15 | -2.614 | 0.84 | air |  |
| 16 | infinity | 1.27 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -90.88598 | -1.18349E-01 | 1.71296E+00 | -2.00829E+00 | 6.98547E-01 | -3.73854E-02 | 1.1894E+00 | -9.09984E-01 | 9.69712E-01 | -4.88947E+00 | 3.39789E+00 | 1.4322E+01 | -3.98717E+01 | 4.44632E+01 | -1.88329E+01 |
| 2 | -90.99999 | -6.88213E-02 | 1.57152E+00 | 5.74892E-01 | -6.2552E+00 | 6.22429E+00 | 4.03135E+00 | -2.3849E+00 | -6.79893E+00 | 5.49542E+00 | -3.26548E+01 | 3.36707E+01 | -1.77006E+01 | 1.43818E+02 | -1.52125E+02 |
| 8 | 0 | 0 | -1.98764E-01 | 0 | -1.12305E+00 | 0 | 3.44772E+00 | 0 | -1.53139E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -8.53616E-02 | 0 | -6.36565E-01 | 0 | 1.06612E+00 | 0 | -5.5569E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 11 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 11 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
