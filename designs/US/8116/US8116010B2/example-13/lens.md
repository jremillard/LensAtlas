# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-13
- source: US8116010B2
- example: Example 13, in text.md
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
lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.4 | 0.812 | 0.153 | 0.429 | -0.000126404 |
| 2 | 1.06 | not given | not given | 0.708 | 0.248 | 0.438 | -0.001389056 |
| 3 | 1.1 | not given | not given | 0.643 | 0.313 | 0.438 | -0.001765688 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.196 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | -1.398 | 0.2 | air | asphere |
| 3 | -2.629 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.968 | d4 | air |  |
| 5 | 2.227 | 0.211 | 1.7995 / 42.2 |  |
| 6 | -6.123 | 0.627 | air |  |
| 7 | infinity | 0.91 | air |  |
| 8 | 5.979 | 0.132 | 1.713 / 53.9 | mask |
| 9 | -1.96 | d9 | air |  |
| 10 | -1.295 | 0.094 | 1.8052 / 25.4 |  |
| 11 | 2.581 | 0.046 | air |  |
| 12 | -68.16 | 0.366 | 1.713 / 53.9 |  |
| 13 | -1.463 | d13 | air |  |
| 14 | 2.071 | 0.294 | 1.713 / 53.9 |  |
| 15 | -4.225 | 0.566 | air |  |
| 16 | infinity | 1.27 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.11433 | -1.04885E-01 | 1.35442E+00 | -1.33015E+00 | 1.31848E-01 | 4.6042E-02 | 6.82126E-01 | -1.58695E-01 | 2.54533E-01 | -1.43722E+00 | 5.67722E-01 | 2.74771E+00 | -6.67328E+00 | 6.88509E+00 | -2.56945E+00 |
| 2 | -0.8645 | -5.64576E-02 | 1.16151E+00 | 2.9824E-01 | -3.14239E+00 | 2.36375E+00 | 1.13462E+00 | -5.71139E-01 | -9.97575E-01 | 2.55271E+00 | -7.18167E+00 | 4.75453E+00 | -6.72567E+00 | 1.89731E+01 | -1.23568E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 13 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 13 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
