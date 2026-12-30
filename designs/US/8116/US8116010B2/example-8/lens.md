# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-8
- source: US8116010B2
- example: Example 8, in text.md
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
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.1 mm at f/2.2, with a half field of 28.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.3 | 0.935 | 0.114 | 0.806 | -0.01061673 |
| 2 | 1.06 | not given | not given | 0.829 | 0.212 | 0.814 | -0.01145685 |
| 3 | 1.1 | not given | not given | 0.755 | 0.264 | 0.837 | -0.0132469 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.915 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | 4.216 | 0.293 | air | asphere |
| 3 | -3.868 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.976 | d4 | air |  |
| 5 | 2.092 | 0.168 | 1.7725 / 49.6 |  |
| 6 | -5.556 | 0.209 | air |  |
| 7 | infinity | 1.209 | air | mask |
| 8 | -7.685 | 0.262 | 1.5686 / 58.6 | asphere |
| 9 | -1.148 | d9 | air | asphere |
| 10 | -1.191 | 0.06 | 1.7552 / 27.5 |  |
| 11 | 2.626 | 0.166 | air |  |
| 12 | -23.674 | 0.267 | 1.5891 / 61.1 |  |
| 13 | -1.298 | 0.005 | air |  |
| 14 | 1.948 | 0.325 | 1.6204 / 60.3 |  |
| 15 | -3.471 | d15 | air |  |
| 16 | infinity | 1.27 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -90.99797 | -1.80629E-01 | 1.69655E+00 | -2.20737E+00 | 1.11705E+00 | 1.36356E-01 | 9.21774E-01 | -1.26542E+00 | 8.82081E-01 | -4.69278E+00 | 3.76442E+00 | 1.45585E+01 | -4.03441E+01 | 4.42576E+01 | -1.84183E+01 |
| 2 | -90.96561 | -1.2204E-01 | 1.33839E+00 | 9.62683E-01 | -6.9145E+00 | 6.53054E+00 | 5.57412E+00 | -1.63486E+00 | -8.81709E+00 | 9.49415E-01 | -3.65107E+01 | 3.68136E+01 | -4.06788E+00 | 1.60775E+02 | -1.78388E+02 |
| 8 | 0 | 0 | -2.67806E-01 | 0 | -1.59101E+00 | 0 | 5.60364E+00 | 0 | -2.67409E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -1.61891E-01 | 0 | -1.01552E+00 | 0 | 2.12085E+00 | 0 | -1.08753E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 8 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 8 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Misprint corrected: A10 of surface 8 is printed as -2.67409E-01, taken as -2.67409E+01. As printed
  the light does not come together at any position, with this one change it does.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
