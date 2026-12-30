# Projection zoom lens, 16 elements, 1 to 2 mm

- lens: US8223435B2/example-6
- source: US8223435B2
- example: Example 6, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display device". It has 16 elements with 6 aspheric surfaces. The focal length is 1 to 2 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 0.766 | 2.529 | 0.32 | 0.022 | -0.003848934 |
| 2 | 1.54 | not given | not given | 0.401 | 1.106 | 1.128 | 1.003 | -0.01584363 |
| 3 | 2 | not given | not given | 0.391 | 0.036 | 1.44 | 1.771 | -0.02746546 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.251 | 0.227 | 1.491 / 57.6 | asphere |
| 2 | -2.541 | 0.076 | air | asphere |
| 3 | 36.413 | 0.087 | 1.5891 / 61.1 |  |
| 4 | 1.393 | 0.495 | air |  |
| 5 | -3.633 | 0.077 | 1.618 / 63.3 |  |
| 6 | 3.254 | d6 | air |  |
| 7 | 334.459 | 0.215 | 1.5814 / 40.7 |  |
| 8 | -3.487 | 0.009 | air |  |
| 9 | 2.938 | 0.177 | 1.7283 / 28.5 |  |
| 10 | 9.538 | d10 | air |  |
| 11 | 2.991 | 0.212 | 1.6259 / 35.7 |  |
| 12 | -1.93 | 0.058 | 1.8052 / 25.4 |  |
| 13 | -4.048 | d13 | air |  |
| 14 | -2.416 | 0.052 | 1.7292 / 54.7 |  |
| 15 | 8.518 | 0.146 | air |  |
| 16 | -1.321 | 0.217 | 1.5686 / 58.6 | asphere |
| 17 | -0.983 | 0.009 | air | asphere |
| 18 | 86.81 | 0.059 | 1.8044 / 39.6 |  |
| 19 | 1.643 | 0.328 | 1.4388 / 94.9 |  |
| 20 | -1.379 | 0.035 | air |  |
| 21 | -1.143 | 0.07 | 1.834 / 37.2 |  |
| 22 | 5.074 | 0.346 | 1.497 / 81.5 |  |
| 23 | -1.551 | 0.009 | air |  |
| 24 | 7.698 | 0.49 | 1.4388 / 94.9 |  |
| 25 | -1.376 | d25 | air |  |
| 26 | -8.834 | 0.164 | 1.491 / 57.6 | asphere |
| 27 | 11.569 | 0.009 | air | asphere |
| 28 | 16.803 | 0.223 | 1.8052 / 25.4 |  |
| 29 | -4.089 | 1.973 | air |  |
| 30 | infinity | 1.691 | 1.5163 / 64.1 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.67166 | -2.74772E-02 | 4.23685E-01 | -2.68043E-01 | -2.778E-02 | 6.99783E-02 | 5.16195E-03 | -1.49718E-02 | -3.49758E-03 | 4.68938E-03 | -5.7324E-04 |
| 2 | -1.73118 | -2.21019E-02 | 3.76675E-01 | -2.29714E-01 | -1.31976E-02 | 2.07797E-02 | 1.27402E-02 | 2.29543E-04 | -3.01162E-03 | 3.42322E-04 | -1.90667E-05 |
| 16 | 0 | 0 | -3.17938E-01 | 0 | -3.28441E-01 | 0 | -9.01064E-01 | 0 | 1.68989E+00 | 0 | 0 |
| 17 | 0 | 0 | -1.46904E-01 | 0 | -1.29239E-01 | 0 | -4.67603E-01 | 0 | 7.43656E-01 | 0 | 0 |
| 26 | 0 | 0 | -1.11954E-01 | 5.113E-03 | 4.39253E-02 | -2.77527E-03 | -1.19212E-02 | 2.03275E-02 | -1.37522E-02 | 0 | 0 |
| 27 | 0 | 0 | -1.0723E-01 | 1.19766E-02 | 3.58815E-02 | 4.68661E-03 | -3.28331E-04 | -1.00365E-02 | 2.3201E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 11 |
| f_2 | focal length | position 2 | 1.54 | mm | 0.00616 | printed | Table 11 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp at
  every position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
