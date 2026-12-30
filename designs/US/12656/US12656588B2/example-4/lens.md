# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.27 to 3.16

- lens: US12656588B2/example-4
- source: US12656588B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 2.27 to 3.16
- half_field_deg: 37.24 to 19.86
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/2.27 to 3.16, with a
half field of 37.24 to 19.86 degrees. The table gives 2 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 2.27 | 37.24 | 30.603 | 26.886 | 3.929 | 18.465 | 1 | 0.8 | 13.50489 |
| 2 | 46.74 | 3.16 | 19.86 | 5.237 | 1 | 29.287 | 4.152 | 15 | 26.869 | 13.71555 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.265 | 2.683 | 1.6471 / 56.09 |  |
| 2 | 29.552 | 6.011 | air |  |
| 3 | 136.963 | 3 | 1.535 / 55.71 | asphere |
| 4 | 67.444 | 19.895 | air | asphere |
| 5 | -123.457 | 2 | 1.497 / 81.55 |  |
| 6 | 77.741 | d6 | air |  |
| 7 | 286.209 | 4.742 | 1.5868 / 40.17 |  |
| 8 | -208.365 | 0.8 | air |  |
| 9 | 109.846 | 11.993 | 1.7342 / 46.77 |  |
| 10 | -43.346 | 1.424 | 1.8 / 39.02 |  |
| 11 | -145.597 | d11 | air |  |
| 12 | 43.31 | 9.496 | 1.497 / 81.55 |  |
| 13 | -200.104 | d13 | air |  |
| 14 | 175.354 | 3 | 1.497 / 81.40 |  |
| 15 | 32.849 | d15 | air |  |
| 16 | -26.275 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -223.455 | 1.072 | air |  |
| 18 | 106.6 | 1.2 | 1.7297 / 25.94 |  |
| 19 | 46.015 | 6.956 | 1.497 / 81.55 |  |
| 20 | -22.604 | d20 | air |  |
| 21 | -50.951 | 5.817 | 1.7333 / 25.76 |  |
| 22 | 34.018 | 5.968 | 1.497 / 81.55 |  |
| 23 | 181.976 | 0.5 | air |  |
| 24 | 77.58 | 7.13 | 1.7608 / 24.81 |  |
| 25 | -59.54 | d25 | air |  |
| 26 | 208.297 | 8.581 | 1.497 / 81.55 |  |
| 27 | -68.935 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | d29 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -97.566 | 3.76858E-05 | -6.581672E-08 | 9.589515E-11 | -3.498563E-14 | -5.631346E-17 | 8.656675E-21 | 9.413949E-23 | 7.531863E-26 | -2.617119E-28 |
| 4 | -22.066 | 3.985965E-05 | -7.538673E-08 | 1.173785E-10 | -1.063416E-13 | 2.897087E-17 | 1.509401E-19 | -1.24563E-22 | -5.816333E-25 | 5.823841E-28 |
| 16 | -5.817 | -5.523879E-05 | 7.121823E-08 | -1.049723E-10 | -5.240867E-12 | 4.665867E-14 | -1.367595E-16 | 9.9041E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 35 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light does not focus at the printed last distance of 10.36 mm: at the wide end it focuses 3.1
  mm further back. Focal lengths and total length agree with the printed values and no single
  misprint could be proven, so one of the spaces behind the last lens is probably wrong. The last
  distance used here is calculated.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
