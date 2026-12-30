# Projection zoom lens with an image inside, 23 elements, 6.34 to 6.66 mm, f/2.04

- lens: US10247927B2/example-2
- source: US10247927B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.34 to 6.66
- f_number: 2.04
- half_field_deg: 66.4 to 65.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The focal
length is 6.34 to 6.66 mm at f/2.04, with a half field of 66.4 to 65.3 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 34. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d27 | d31 | d33 | d44 |
|---|---|---|---|---|---|---|---|
| 1 | 6.34 | 2.04 | 66.4 | 8.53 | 26.6 | 10.41 | 1.226281 |
| 2 | 6.66 | 2.04 | 65.3 | 9.95 | 20.99 | 14.6 | 1.223836 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.8948 | 8.7124 | 1.491 / 57.58 | asphere |
| 2 | -85.9484 | 4.08 | air | asphere |
| 3 | 76.7479 | 4.3562 | 1.6968 / 55.53 |  |
| 4 | 32.1961 | 8.7938 | air |  |
| 5 | 60.9856 | 4.3553 | 1.91082 / 35.25 |  |
| 6 | 21.7102 | 11.9862 | air |  |
| 7 | -69.5592 | 1.5435 | 1.6779 / 55.34 |  |
| 8 | 39.3982 | 22.6667 | air |  |
| 9 | 389.0571 | 8.7052 | 1.834 / 37.16 |  |
| 10 | -59.0949 | 1.893 | air |  |
| 11 | 77.4454 | 2.4799 | 1.89286 / 20.36 |  |
| 12 | 215.5324 | 31.5773 | air |  |
| 13 | -173.6166 | 1.5567 | 1.71736 / 29.52 |  |
| 14 | 36.7946 | 14.7432 | 1.497 / 81.61 |  |
| 15 | -31.3946 | 0.3744 | air |  |
| 16 | 83.7757 | 11.9376 | 1.6968 / 55.53 |  |
| 17 | -34.3955 | 1.7775 | 1.80518 / 25.46 |  |
| 18 | 42.6694 | 11.5185 | 1.497 / 81.61 |  |
| 19 | -71.6451 | 20.02 | air |  |
| 20 | -160.7868 | 5.8498 | 1.491 / 57.58 | asphere |
| 21 | -89.3202 | 18.0692 | air | asphere |
| 22 | 303.3488 | 10.4863 | 1.80518 / 25.46 |  |
| 23 | -79.1122 | 29.0123 | air |  |
| 24 | 35.3996 | 8.6345 | 1.80518 / 25.46 |  |
| 25 | 80.5805 | 16.7301 | air |  |
| 26 | -71.1261 | 1.644 | 1.51742 / 52.43 |  |
| 27 | 49.7091 | d27 | air |  |
| 28 | -113.3374 | 1.5151 | 1.51633 / 64.14 |  |
| 29 | 55.6338 | 2.9322 | air |  |
| 30 | 153.6165 | 6.223 | 1.804 / 46.58 |  |
| 31 | -48.3707 | d31 | air |  |
| 32 | 69.9069 | 3.1546 | 1.59282 / 68.62 |  |
| 33 | -119.4918 | d33 | air |  |
| 34 | 34.9272 | 5.401 | 1.53172 / 48.84 |  |
| 35 | 21.4022 | 9.0568 | air |  |
| 36 | -17.2184 | 1.1226 | 1.80518 / 25.46 |  |
| 37 | -169.3023 | 5.3285 | 1.59282 / 68.62 |  |
| 38 | -22.0459 | 0.0383 | air |  |
| 39 | 253.625 | 7.1006 | 1.497 / 81.61 |  |
| 40 | -30.0789 | 16.2734 | air |  |
| 41 | 67.8724 | 6.2187 | 1.89286 / 20.36 |  |
| 42 | -294.3287 | 22.4034 | air |  |
| 43 | infinity | 31.1159 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | d44 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.22463406 | 3.2613996E-04 | 8.3596205E-06 | -4.2016709E-07 | 4.4323836E-09 | 9.3506513E-11 | -2.6378717E-12 | 2.0544121E-15 | 6.5217158E-16 | -6.7868336E-18 | -5.1050362E-20 | 1.2847964E-21 | -2.9819973E-24 | -7.5443485E-26 | 4.5974345E-28 |
| 2 | -15.999999 | 5.6729572E-04 | -7.2077418E-05 | 1.1130131E-05 | -1.192472E-06 | 8.8878392E-08 | -4.7128424E-09 | 1.811088E-10 | -5.1022909E-12 | 1.0548542E-13 | -1.5819586E-15 | 1.6737201E-17 | -1.1836093E-19 | 5.0174322E-22 | -9.6362739E-25 |
| 20 | -16 | -2.1940619E-05 | 2.4712723E-05 | -2.4653262E-06 | 1.6502151E-07 | -2.5045504E-08 | 2.2390745E-09 | -9.5801696E-11 | 1.0743948E-12 | 3.7692915E-14 | 1.4993653E-15 | -2.1084521E-16 | 6.6516332E-18 | -7.8264647E-20 | 2.1005731E-22 |
| 21 | -6.2188357 | -2.0690856E-05 | 3.2551947E-05 | -1.0652502E-06 | -1.0724668E-07 | 7.9032131E-09 | -3.354701E-10 | 1.4536588E-11 | -3.8913627E-13 | 1.3035044E-15 | 1.9491801E-17 | 1.0106423E-17 | -4.1192407E-19 | 6.1157273E-21 | -3.480936E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | Table 4 |
| f_2 | focal length | position 2 | 6.66 | mm | 0.0266 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
