# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/2.01 to 2.55

- lens: US12656588B2/example-3
- source: US12656588B2
- example: Example 3, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 2.01 to 2.55
- half_field_deg: 37.25 to 19.82
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/2.01 to 2.55, with a
half field of 37.25 to 19.82 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2390 from surface 1.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.48 | 2.01 | 37.25 | 27.104 | 18.022 | 2.232 | 18.021 | 1 | 0.8 |
| 2 | 46.74 | 2.55 | 19.82 | 4.277 | 1 | 24.379 | 4.057 | 15 | 18.347 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.375 | 5.5 | 1.7373 / 30.88 |  |
| 2 | 28.344 | 14.135 | air |  |
| 3 | 33.256 | 5.5 | 1.535 / 55.71 | asphere |
| 4 | 27.343 | 21.056 | air | asphere |
| 5 | -78.448 | 2 | 1.497 / 81.55 |  |
| 6 | 57.525 | d6 | air |  |
| 7 | 177.383 | 5.425 | 1.795 / 32.34 |  |
| 8 | -106.272 | 0.8 | air |  |
| 9 | 59.425 | 10.098 | 1.795 / 36.98 |  |
| 10 | -61.544 | 1.2 | 1.7824 / 23.45 |  |
| 11 | 1251.863 | d11 | air |  |
| 12 | 45.449 | 6.698 | 1.497 / 81.55 |  |
| 13 | -341.496 | d13 | air |  |
| 14 | -115.03 | 1.2 | 1.795 / 36.55 |  |
| 15 | 33.979 | d15 | air |  |
| 16 | -23.85 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -57.598 | 0.532 | air |  |
| 18 | 120.632 | 1.2 | 1.768 / 34.15 |  |
| 19 | 43.186 | 8.724 | 1.497 / 81.55 |  |
| 20 | -22.039 | d20 | air |  |
| 21 | -45.43 | 1.2 | 1.795 / 23.00 |  |
| 22 | 49.551 | 6.373 | 1.497 / 81.55 |  |
| 23 | -131.779 | 0.5 | air |  |
| 24 | 157.946 | 7.708 | 1.795 / 23.25 |  |
| 25 | -49.81 | d25 | air |  |
| 26 | 101.434 | 7.352 | 1.497 / 81.55 |  |
| 27 | -79.439 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -2.48 | -1.921889E-06 | 2.74945E-09 | -1.137669E-11 | 2.742414E-14 | -7.865071E-18 | -3.322011E-20 | 1.290167E-23 | 5.703587E-26 | -5.236582E-29 |
| 4 | -0.679 | -1.496663E-05 | 3.457696E-09 | -8.074308E-12 | 1.562949E-14 | -9.657205E-18 | 2.167155E-20 | -7.022882E-23 | 5.069303E-26 | -5.523376E-30 |
| 16 | 1.96 | -1.179549E-07 | 4.435432E-08 | -1.173702E-10 | -1.551758E-12 | 4.665869E-14 | -1.367594E-16 | 3.154836E-27 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 24 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the telephoto end the printed spaces focus 0.4 mm behind the printed image place. The same
  small difference appears in examples 1 to 8 of the patent.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
