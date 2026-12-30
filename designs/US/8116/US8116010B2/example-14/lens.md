# Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2

- lens: US8116010B2/example-14
- source: US8116010B2
- example: Example 14, in text.md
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
- Stop: 0.39 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.2 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 28.3 | 1.004 | 0.104 | 0.019 | 0.0003446922 |
| 2 | 1.06 | not given | not given | 0.902 | 0.17 | 0.055 | -0.0006145963 |
| 3 | 1.1 | not given | not given | 0.839 | 0.215 | 0.072 | -0.001242759 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.782 | 0.209 | 1.491 / 57.6 | asphere |
| 2 | 1.478 | 0.351 | air | asphere |
| 3 | -4.504 | 0.065 | 1.4875 / 70.2 |  |
| 4 | 0.964 | d4 | air |  |
| 5 | 2.674 | 0.169 | 1.804 / 46.6 |  |
| 6 | -3.282 | 0.209 | air |  |
| 7 | infinity | 0.962 | air | mask |
| 8 | -8.571 | 0.261 | 1.5686 / 58.6 | asphere |
| 9 | -1.016 | d9 | air | asphere |
| 10 | -1.142 | 0.06 | 1.8052 / 25.4 |  |
| 11 | 2.845 | 0.312 | air |  |
| 12 | -7.092 | 0.265 | 1.6031 / 60.6 |  |
| 13 | -1.233 | d13 | air |  |
| 14 | 2.255 | 0.293 | 1.6516 / 58.5 |  |
| 15 | -3.887 | 0.744 | air |  |
| 16 | infinity | 1.268 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -90.99968 | -1.17759E-01 | 1.68776E+00 | -2.34381E+00 | 1.08749E+00 | 2.43947E-01 | 1.05228E+00 | -1.24535E+00 | 8.13133E-01 | -4.87257E+00 | 3.71974E+00 | 1.47645E+01 | -4.08095E+01 | 4.5049E+01 | -1.88998E+01 |
| 2 | -19.202 | -6.16488E-02 | 1.43517E+00 | 8.7442E-01 | -7.02837E+00 | 6.37656E+00 | 5.51182E+00 | -1.30792E+00 | -8.04371E+00 | 1.88898E+00 | -3.68999E+01 | 3.54598E+01 | -7.97185E+00 | 1.60141E+02 | -1.74774E+02 |
| 8 | 0 | 0 | -2.4807E-01 | 0 | -1.13455E+00 | 0 | 2.46754E+00 | 0 | -2.20906E+01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -8.29337E-02 | 0 | -6.22022E-01 | 0 | -5.23476E-01 | 0 | -6.77872E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 14 |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | Table 14 |
| f_3 | focal length | position 3 | 1.1 | mm | 0.0044 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
