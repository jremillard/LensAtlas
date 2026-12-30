# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.95 to 2.52

- lens: US12656588B2/example-5
- source: US12656588B2
- example: Example 5, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 1.95 to 2.52
- half_field_deg: 37.25 to 19.82
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/1.95 to 2.52, with a
half field of 37.25 to 19.82 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 1.95 | 37.25 | 37.676 | 20.53 | 1.982 | 14.587 | 1 | 0.8 |
| 2 | 46.74 | 2.52 | 19.82 | 6.02 | 1 | 25.847 | 3.985 | 15 | 24.466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.939 | 2 | 1.5558 / 68.60 |  |
| 2 | 32.537 | 3.665 | air |  |
| 3 | 15.549 | 3 | 1.535 / 55.71 | asphere |
| 4 | 12.523 | 14.297 | air | asphere |
| 5 | -557.265 | 2 | 1.497 / 81.55 |  |
| 6 | 66.36 | d6 | air |  |
| 7 | 397.982 | 3.481 | 1.6641 / 40.16 |  |
| 8 | -227.693 | 0.8 | air |  |
| 9 | 62.986 | 10.058 | 1.7434 / 35.11 |  |
| 10 | -64.323 | 1.2 | 1.7561 / 24.69 |  |
| 11 | -526.631 | d11 | air |  |
| 12 | 46.208 | 6.694 | 1.497 / 81.55 |  |
| 13 | -288.115 | d13 | air |  |
| 14 | -256.013 | 1.5 | 1.5242 / 60.38 |  |
| 15 | 40.96 | d15 | air |  |
| 16 | -24.492 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -82.584 | 1.282 | air |  |
| 18 | -816.161 | 1.2 | 1.8 / 24.68 |  |
| 19 | 66.8 | 6.229 | 1.497 / 81.55 |  |
| 20 | -22.381 | d20 | air |  |
| 21 | -30.878 | 1.2 | 1.76 / 24.58 |  |
| 22 | 61.12 | 6.54 | 1.497 / 81.55 |  |
| 23 | -50.075 | 0.5 | air |  |
| 24 | 257.848 | 7.248 | 1.776 / 23.87 |  |
| 25 | -41.149 | d25 | air |  |
| 26 | 57.577 | 6.026 | 1.497 / 81.55 |  |
| 27 | -556.091 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.064 | -4.543884E-05 | 5.142926E-08 | -1.981882E-11 | -6.325852E-15 | -6.608506E-18 | 6.220969E-21 | 1.003789E-23 | 8.495362E-27 | -1.861311E-29 |
| 4 | -1.322 | -4.144394E-05 | 6.291342E-08 | -4.604434E-11 | 1.196304E-14 | -7.291598E-18 | -6.518703E-21 | 2.227396E-23 | 1.002368E-26 | -2.903444E-29 |
| 16 | -0.324 | -1.321671E-05 | -5.59002E-08 | 6.385357E-10 | -7.381142E-12 | 4.692765E-14 | -1.367595E-16 | 9.464307E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 46 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 46 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the telephoto end the printed spaces focus 0.4 mm behind the printed image place. The same
  small difference appears in examples 1 to 8 of the patent.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
