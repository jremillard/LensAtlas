# Projection lens with variable focal length, 7 elements, 1 to 1.16 mm, f/2.1

- lens: US8116010B2/example-10
- source: US8116010B2
- example: Example 10, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.16
- f_number: 2.1
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 2 aspheric surfaces. The focal length is
1 to 1.16 mm at f/2.1, with a half field of 28.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.44 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.1 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.1 | 28.1 | 0.885 | 0.142 | 0.651 | -0.009922739 |
| 2 | 1.08 | not given | not given | 0.717 | 0.236 | 0.684 | -0.01273364 |
| 3 | 1.16 | not given | not given | 0.578 | 0.338 | 0.707 | -0.01434744 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.065 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | -6.827 | 0.328 | air | asphere |
| 3 | -3.639 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.979 | d4 | air |  |
| 5 | 2.404 | 0.186 | 1.804 / 46.6 |  |
| 6 | -4.875 | 0.365 | air |  |
| 7 | infinity | 1.1 | air | mask |
| 8 | 12.949 | 0.14 | 1.7292 / 54.7 |  |
| 9 | -1.661 | d9 | air |  |
| 10 | -1.125 | 0.104 | 1.8052 / 25.4 |  |
| 11 | 2.861 | 0.059 | air |  |
| 12 | -9.353 | 0.365 | 1.713 / 53.9 |  |
| 13 | -1.41 | 0.189 | air |  |
| 14 | 2.22 | 0.303 | 1.713 / 53.9 |  |
| 15 | -3.186 | d15 | air |  |
| 16 | infinity | 1.268 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -16.92814 | -9.95702E-02 | 1.31006E+00 | -1.30524E+00 | 2.22254E-01 | 4.535E-02 | 6.20484E-01 | -2.2146E-01 | 2.45061E-01 | -1.41401E+00 | 6.44479E-01 | 2.84112E+00 | -6.78317E+00 | 6.94351E+00 | -2.64884E+00 |
| 2 | 2.30292 | -6.41762E-02 | 1.07416E+00 | 2.80957E-01 | -3.18233E+00 | 2.66761E+00 | 1.41093E+00 | -7.34683E-01 | -1.5974E+00 | 1.9692E+00 | -7.33039E+00 | 5.77029E+00 | -5.0779E+00 | 2.03886E+01 | -1.58439E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 10 |
| f_2 | focal length | position 2 | 1.08 | mm | 0.00432 | printed | Table 10 |
| f_3 | focal length | position 3 | 1.16 | mm | 0.00464 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
