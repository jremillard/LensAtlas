# Projection zoom lens, 15 elements, 22.48 to 46.74 mm, f/1.99 to 2.64

- lens: US12656588B2/example-6
- source: US12656588B2
- example: Example 6, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 46.74
- f_number: 1.99 to 2.64
- half_field_deg: 37.22 to 19.87
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 46.74 mm at f/1.99 to 2.64, with a
half field of 37.22 to 19.87 degrees. The table gives 2 positions.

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
| 1 | 22.48 | 1.99 | 37.22 | 31.085 | 23.153 | 8.132 | 14.894 | 1 | 0.8 |
| 2 | 46.74 | 2.64 | 19.87 | 4.78 | 1 | 28.969 | 4.134 | 15 | 24.973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.292 | 2.197 | 1.6027 / 62.17 |  |
| 2 | 32.237 | 1.206 | air |  |
| 3 | 16.001 | 3 | 1.535 / 55.71 | asphere |
| 4 | 12.528 | 19.868 | air | asphere |
| 5 | -91.311 | 2 | 1.497 / 81.55 |  |
| 6 | 124.539 | d6 | air |  |
| 7 | 281.199 | 3.579 | 1.6053 / 37.02 |  |
| 8 | -381.374 | 0.8 | air |  |
| 9 | 92.486 | 11.392 | 1.7512 / 33.89 |  |
| 10 | -46.958 | 1.2 | 1.7933 / 23.23 |  |
| 11 | -137.134 | d11 | air |  |
| 12 | 45.232 | 7.554 | 1.497 / 81.55 |  |
| 13 | -212.664 | d13 | air |  |
| 14 | -67.914 | 1.5 | 1.5414 / 52.59 |  |
| 15 | 39.754 | d15 | air |  |
| 16 | -25.577 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -46.244 | 0.504 | air |  |
| 18 | 362.587 | 1.2 | 1.7471 / 30.53 |  |
| 19 | 57.584 | 6.431 | 1.497 / 81.55 |  |
| 20 | -23.641 | d20 | air |  |
| 21 | -38.886 | 1.2 | 1.7617 / 24.45 |  |
| 22 | 48.334 | 5.499 | 1.497 / 81.55 |  |
| 23 | -142.394 | 0.5 | air |  |
| 24 | 143.115 | 7.43 | 1.7588 / 24.81 |  |
| 25 | -41.803 | d25 | air |  |
| 26 | 54.108 | 6.143 | 1.497 / 81.55 |  |
| 27 | -575.52 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.87 | -3.423103E-05 | 2.897891E-08 | -1.758485E-11 | 7.938707E-15 | -3.788005E-18 | -6.154406E-21 | 1.423144E-24 | 1.47032E-26 | -1.411216E-29 |
| 4 | -0.932 | -4.150408E-05 | 3.970822E-08 | -3.092392E-11 | 1.54935E-14 | -4.075415E-18 | -2.308131E-21 | -3.64693E-24 | -3.677325E-26 | 3.708854E-29 |
| 16 | 1.811 | 2.882926E-06 | 1.67427E-08 | 2.880551E-10 | -4.739456E-12 | 4.665867E-14 | -1.367595E-16 | 9.456856E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 57 |
| f_2 | focal length | position 2 | 46.74 | mm | 0.187 | printed | Table 57 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At the telephoto end the printed spaces focus 0.4 mm behind the printed image place. The same
  small difference appears in examples 1 to 8 of the patent.
- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
