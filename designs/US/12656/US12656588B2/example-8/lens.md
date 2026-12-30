# Projection zoom lens, 14 elements, 22.48 to 46.74 mm, f/2.07 to 2.93

- lens: US12656588B2/example-8
- source: US12656588B2
- example: Example 8, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 2.07 to 2.93
- half_field_deg: 37.23 to 19.93
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 14
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/2.07 to 2.93, with a
half field of 37.23 to 19.93 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 2.07 | 37.23 | 34.755 | 31.06 | 1.936 | 16.396 | 1 | 0.8 |
| 2 | 46.74 | 2.93 | 19.93 | 4.63 | 1 | 32.549 | 3.241 | 15 | 29.353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.962 | 5 | 1.6295 / 58.68 |  |
| 2 | 39.581 | 2.011 | air |  |
| 3 | 16.5 | 2.778 | 1.535 / 55.71 | asphere |
| 4 | 13.103 | 29.195 | air | asphere |
| 5 | -112.551 | 2 | 1.497 / 81.55 |  |
| 6 | 65.032 | d6 | air |  |
| 7 | 173.671 | 8.366 | 1.6821 / 51.70 |  |
| 8 | -123.707 | 3.149 | air |  |
| 9 | 66.777 | 5.882 | 1.795 / 43.00 |  |
| 10 | 237.534 | d10 | air |  |
| 11 | 57.059 | 8.043 | 1.497 / 81.55 |  |
| 12 | -259.062 | d12 | air |  |
| 13 | -294.992 | 1.2 | 1.7609 / 24.30 |  |
| 14 | 70.788 | d14 | air |  |
| 15 | -34.025 | 1.4 | 1.5831 / 59.39 | asphere |
| 16 | 210.141 | 1.374 | air |  |
| 17 | 94.532 | 1.2 | 1.5747 / 42.49 |  |
| 18 | 36.52 | 7.617 | 1.497 / 81.55 |  |
| 19 | -24.355 | d19 | air |  |
| 20 | -39.46 | 1.2 | 1.76 / 24.86 |  |
| 21 | 44.268 | 5.677 | 1.497 / 81.55 |  |
| 22 | -176.04 | 0.5 | air |  |
| 23 | 120.279 | 6.995 | 1.795 / 23.00 |  |
| 24 | -47.581 | d24 | air |  |
| 25 | 54.32 | 5.817 | 1.497 / 81.55 |  |
| 26 | 981.909 | 5.1 | air |  |
| 27 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 28 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1.306 | -3.94285E-05 | 5.7069E-08 | -3.05384E-11 | -1.74314E-14 | 1.62947E-17 | 2.37764E-20 | -1.98521E-23 | -1.48316E-26 | 1.36755E-29 |
| 4 | -1.414 | -3.68955E-05 | 6.45859E-08 | -5.20542E-11 | 5.87114E-15 | -4.74399E-19 | 1.74491E-20 | 4.19252E-23 | -1.11095E-25 | 6.32979E-29 |
| 15 | -7.273 | -3.53136E-05 | 1.47743E-08 | 3.20907E-10 | -6.30916E-12 | 4.66587E-14 | -1.36759E-16 | 1.82597E-28 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 79 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 79 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the telephoto end the printed spaces focus 0.5 mm behind the printed image place. The same
  small difference appears in examples 1 to 8 of the patent.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
