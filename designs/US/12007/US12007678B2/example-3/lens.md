# Projection lens with an image inside, 25 elements, -11.2 mm, f/2.18

- lens: US12007678B2/example-3
- source: US12007678B2
- example: Example 3, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.2
- f_number: 2.18
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.2 mm at f/2.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1507 from surface 1.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -152.638 | 7.5 | 1.50919 / 56.32 | asphere |
| 2 | 153.159 | 15.71 | air | asphere |
| 3 | 108.434 | 3.86 | 1.83481 / 42.74 |  |
| 4 | 42.98 | 19.25 | air |  |
| 5 | 169.605 | 3.23 | 1.83481 / 42.74 |  |
| 6 | 39.955 | 21.74 | air |  |
| 7 | -68.261 | 2.84 | 1.497 / 81.61 |  |
| 8 | 129.38 | 32.04 | air |  |
| 9 | 338.251 | 10.53 | 1.883 / 40.81 |  |
| 10 | -116.357 | 0.17 | air |  |
| 11 | 137.829 | 9.57 | 1.883 / 40.81 |  |
| 12 | 1447.203 | 66.88 | air |  |
| 13 | 101.352 | 9.57 | 1.618 / 63.40 |  |
| 14 | -65.049 | 7.69 | air |  |
| 15 | -46.581 | 2 | 1.738 / 32.33 |  |
| 16 | 164.386 | 3.95 | air |  |
| 17 | -123.147 | 2.6 | 1.86966 / 20.02 |  |
| 18 | 171.915 | 2.96 | air |  |
| 19 | 320.92 | 14.87 | 1.497 / 81.61 |  |
| 20 | -50.43 | 3.72 | air |  |
| 21 | 333.821 | 14.05 | 1.437 / 95.10 |  |
| 22 | -69.817 | 0.47 | air |  |
| 23 | -183.974 | 4.9 | 1.437 / 95.10 |  |
| 24 | -96.826 | 0.46 | air |  |
| 25 | 2256.117 | 7.4 | 1.58699 / 59.48 | asphere |
| 26 | -128.97 | 165.86 | air | asphere |
| 27 | -1009.561 | 11.94 | 1.83481 / 42.72 |  |
| 28 | -130.114 | 50.09 | air |  |
| 29 | -187.282 | 11 | 1.738 / 32.33 |  |
| 30 | 149.102 | 9.21 | air |  |
| 31 | -546.981 | 10.9 | 1.83481 / 42.72 |  |
| 32 | -95.324 | 61.58 | air |  |
| 33 | -114.486 | 8.94 | 1.437 / 95.10 |  |
| 34 | -75.872 | 116.94 | air |  |
| 35 | infinity | 14.77 | air | stop |
| 36 | 1155.479 | 3.3 | 1.48749 / 70.24 |  |
| 37 | -300.335 | 17.32 | air |  |
| 38 | 143.824 | 13.5 | 1.437 / 95.10 |  |
| 39 | -80.152 | 4.19 | air |  |
| 40 | -72.98 | 2 | 1.738 / 32.33 |  |
| 41 | 492.227 | 12.27 | air |  |
| 42 | 56.409 | 11.49 | 1.437 / 95.10 |  |
| 43 | -413.987 | 0.62 | air |  |
| 44 | -276.257 | 3.25 | 1.738 / 32.33 |  |
| 45 | 69.14 | 12.34 | air |  |
| 46 | 458.239 | 8.45 | 1.437 / 95.10 |  |
| 47 | -128.75 | 8 | air |  |
| 48 | 210.805 | 3.89 | 1.86966 / 20.02 |  |
| 49 | 919.839 | 19.59 | air |  |
| 50 | -500.433 | 6.66 | 1.86966 / 20.02 |  |
| 51 | -115.241 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 37.75 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -119.7103 | 1.366428E-04 | -6.430187E-07 | -1.558731E-08 | 1.020358E-10 | 2.651448E-12 | -1.815337E-14 | -7.192103E-17 | 1.889734E-19 | 5.379147E-22 | -5.571374E-23 | 1.151431E-24 | 1.403591E-26 | -1.427416E-28 | 6.741919E-31 | -1.137267E-32 | 8.28762E-35 | 0 |
| 2 | 1.9244 | 1.861998E-04 | -5.392909E-07 | -2.183333E-08 | -1.786044E-10 | 6.967365E-13 | 9.821237E-15 | 9.828223E-16 | -3.650778E-18 | 1.015785E-19 | -2.949327E-21 | -3.430402E-23 | 1.663389E-25 | 1.036457E-26 | -5.85299E-29 | -1.134273E-31 | -6.691283E-35 | 0 |
| 25 | 0 | 0 | 2.424794E-06 | 0 | -2.348936E-09 | 0 | -5.616765E-13 | 0 | 1.123729E-15 | 0 | -1.569325E-18 | 0 | 1.095975E-21 | 0 | -1.716377E-25 | 0 | -4.181907E-29 | 5.564477E-33 |
| 26 | 0 | 0 | 4.501771E-06 | 0 | -2.769279E-09 | 0 | -2.504772E-13 | 0 | 1.230737E-16 | 0 | 8.374809E-21 | 0 | 1.249824E-22 | 0 | 2.577756E-26 | 0 | -3.943275E-29 | 6.609295E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.2 | mm | 0.0448 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
