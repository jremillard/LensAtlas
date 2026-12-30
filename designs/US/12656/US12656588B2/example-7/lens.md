# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.99 to 2.58

- lens: US12656588B2/example-7
- source: US12656588B2
- example: Example 7, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 1.99 to 2.58
- half_field_deg: 37.25 to 19.81
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/1.99 to 2.58, with a
half field of 37.25 to 19.81 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 1.99 | 37.25 | 30.046 | 23.079 | 2.179 | 14.727 | 1 | 0.8 |
| 2 | 46.74 | 2.58 | 19.81 | 4.948 | 1 | 25.915 | 4.012 | 15 | 20.757 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.915 | 2 | 1.6277 / 59.00 |  |
| 2 | 36.286 | 0.502 | air |  |
| 3 | 18.568 | 3 | 1.535 / 55.71 | asphere |
| 4 | 14.233 | 15.009 | air | asphere |
| 5 | -231.919 | 2 | 1.497 / 81.55 |  |
| 6 | 72.737 | d6 | air |  |
| 7 | 445.598 | 3.339 | 1.7443 / 34.64 |  |
| 8 | -240.461 | 0.8 | air |  |
| 9 | 65.72 | 8.839 | 1.7681 / 39.84 |  |
| 10 | -88.457 | 1.2 | 1.7869 / 23.46 |  |
| 11 | -312.433 | d11 | air |  |
| 12 | 41.848 | 6.987 | 1.497 / 81.55 |  |
| 13 | -379.14 | d13 | air |  |
| 14 | -150.238 | 1.5 | 1.524 / 70.08 |  |
| 15 | 37.195 | d15 | air |  |
| 16 | -25.407 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -62.451 | 0.986 | air |  |
| 18 | 1431.814 | 1.2 | 1.7716 / 24.04 |  |
| 19 | 63.162 | 6.687 | 1.497 / 81.55 |  |
| 20 | -21.674 | d20 | air |  |
| 21 | -33.338 | 1.2 | 1.769 / 24.14 |  |
| 22 | 56.312 | 5.693 | 1.497 / 81.55 |  |
| 23 | -89.414 | 0.5 | air |  |
| 24 | 220.449 | 7.275 | 1.7791 / 23.75 |  |
| 25 | -40.467 | d25 | air |  |
| 26 | 64.225 | 6.335 | 1.497 / 81.55 |  |
| 27 | -176.12 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.857 | -3.506689E-05 | 4.174401E-08 | -2.775328E-11 | 3.658176E-15 | 5.401274E-19 | 3.64858E-21 | 6.878197E-25 | 5.831342E-28 | -4.975566E-30 |
| 4 | -0.93 | -4.304864E-05 | 5.571541E-08 | -4.481662E-11 | 1.129537E-14 | 1.986394E-18 | 8.41904E-22 | 3.280987E-24 | -9.961047E-27 | 2.461402E-31 |
| 16 | 1.968 | 2.914886E-07 | 3.273176E-10 | 4.377748E-10 | -5.020649E-12 | 4.665867E-14 | -1.367595E-16 | 9.483554E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 68 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 68 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the telephoto end the printed spaces focus 0.5 mm behind the printed image place. The same
  small difference appears in examples 1 to 8 of the patent.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
