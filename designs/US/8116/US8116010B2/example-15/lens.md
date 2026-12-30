# Projection lens with variable focal length, 7 elements, 1 to 1.2 mm, f/2

- lens: US8116010B2/example-15
- source: US8116010B2
- example: Example 15, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 2
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with variable focal length by Fujifilm from the patent "Projection variable focus
lens and projection display device". It has 7 elements with 4 aspheric surfaces. The focal length is
1 to 1.2 mm at f/2, with a half field of 28.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4 behind surface 7, calculated.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/2
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 28.2 | 0.918 | 1.108 | 0.109 | 0.038 | -0.001320832 |
| 2 | 1.12 | not given | not given | 0.734 | 1.031 | 0.305 | 0.102 | -0.003796491 |
| 3 | 1.2 | not given | not given | 0.632 | 0.99 | 0.436 | 0.114 | -0.005311338 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.088 | 0.19 | 1.491 / 57.6 | asphere |
| 2 | 2.048 | 0.409 | air | asphere |
| 3 | -5.144 | 0.064 | 1.4875 / 70.2 |  |
| 4 | 1.016 | d4 | air |  |
| 5 | 3.378 | 0.182 | 1.804 / 46.6 |  |
| 6 | -2.886 | 0.209 | air |  |
| 7 | infinity | d7 | air | mask |
| 8 | -4.16 | 0.287 | 1.5686 / 58.6 | asphere |
| 9 | -1.097 | d9 | air | asphere |
| 10 | -1.204 | 0.06 | 1.8052 / 25.4 |  |
| 11 | 2.871 | 0.159 | air |  |
| 12 | 38.705 | 0.313 | 1.713 / 53.9 |  |
| 13 | -1.419 | d13 | air |  |
| 14 | 2.126 | 0.341 | 1.6779 / 55.3 |  |
| 15 | -4.771 | 0.707 | air |  |
| 16 | infinity | 1.268 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.08199 | -2.3793E-01 | 1.64356E+00 | -1.91712E+00 | 6.45029E-01 | -4.35991E-02 | 1.26667E+00 | -8.2095E-01 | 1.08856E+00 | -4.95585E+00 | 3.32481E+00 | 1.42369E+01 | -4.13979E+01 | 4.54717E+01 | -1.81254E+01 |
| 2 | -36.22532 | -1.92253E-01 | 1.8582E+00 | 3.5472E-01 | -6.63218E+00 | 5.86649E+00 | 4.4376E+00 | -7.3336E-01 | -4.7026E+00 | 6.19977E+00 | -3.67678E+01 | 2.60732E+01 | -2.82464E+01 | 1.46702E+02 | -1.24537E+02 |
| 8 | 0 | 0 | -1.11805E-01 | 0 | -6.1789E-01 | 0 | 1.40068E+00 | 0 | -8.20641E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -3.49844E-02 | 0 | -3.22689E-01 | 0 | 2.59781E-02 | 0 | -2.77559E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 15 |
| f_2 | focal length | position 2 | 1.12 | mm | 0.00448 | printed | Table 15 |
| f_3 | focal length | position 3 | 1.2 | mm | 0.0048 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this place the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
