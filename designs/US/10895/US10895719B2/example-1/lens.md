# Projection zoom lens, 14 elements, 18.5 to 29.64 mm, f/1.5 to 1.99

- lens: US10895719B2/example-1
- source: US10895719B2
- example: Example 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.5 to 29.64
- f_number: 1.5 to 1.99
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 14
elements with 4 aspheric surfaces. The focal length is 18.5 to 29.64 mm at f/1.5 to 1.99. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1650 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 1.5 | not given | 16.13 | 29.7 | 2.51 | 5.08 | 1.96 | 0.5 |
| 2 | 29.64 | 1.99 | not given | 4.18 | 15.79 | 22.43 | 4 | 7.98 | 2.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.388 | 3.8 | 1.50942 / 55.88 | asphere |
| 2 | -36.84 | 0.4 | air | asphere |
| 3 | 85.753 | 2 | 1.497 / 81.54 |  |
| 4 | 23.295 | 12.3 | air |  |
| 5 | -32.277 | 1.2 | 1.497 / 81.54 |  |
| 6 | 176.971 | d6 | air |  |
| 7 | -19221.1 | 9.22 | 1.834 / 37.16 |  |
| 8 | -29.177 | 1.3 | 1.84666 / 23.78 |  |
| 9 | -87.595 | 0.2 | air |  |
| 10 | 70.26 | 4.56 | 1.84666 / 23.78 |  |
| 11 | -400.911 | d11 | air |  |
| 12 | 63.847 | 5.67 | 1.7725 / 49.60 |  |
| 13 | -41.475 | 1.1 | 1.7847 / 26.29 |  |
| 14 | -346.683 | d14 | air |  |
| 15 | -46.338 | 1 | 1.71736 / 29.52 |  |
| 16 | 53.398 | d16 | air |  |
| 17 | -113.884 | 4.36 | 1.7432 / 49.29 | asphere |
| 18 | -27.087 | d18 | air | asphere |
| 19 | -27.432 | 1.2 | 1.69895 / 30.13 |  |
| 20 | 33.481 | 8.25 | 1.497 / 81.54 |  |
| 21 | -36.343 | 0.2 | air |  |
| 22 | 99.62 | 5.05 | 1.80809 / 22.76 |  |
| 23 | -77.605 | d23 | air |  |
| 24 | 268.025 | 5.98 | 1.497 / 81.54 |  |
| 25 | -42.479 | 5 | air |  |
| 26 | infinity | 28.82 | 1.5163 / 64.14 | plane plate |
| 27 | infinity | 6.685 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.52 | 1.884E-05 | -3.042E-08 | 4.141E-11 | -3.542E-14 | 2.387E-17 | -5.701E-21 |
| 2 | -8.149 | 1.867E-05 | -3.362E-08 | 4.668E-11 | -4.293E-14 | 4.143E-17 | -1.671E-20 |
| 17 | -1.84 | -1.821E-05 | -1.084E-08 | -8.305E-10 | 2.863E-12 | 1.062E-14 | -2.2E-16 |
| 18 | 0.592 | -4.586E-06 | -9.462E-09 | -3.565E-10 | -1.821E-12 | 2.926E-14 | -1.729E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | Table 1 |
| f_2 | focal length | position 2 | 29.64 | mm | 0.119 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- Misprint corrected: A10 of surface 17 is printed 2.863E-14 and taken as 2.863E-12. Example 2
  prints 2.517E-12 for the same surface. The blur away from the axis then drops from about 0.05 mm
  to a few thousandths of a millimeter. No other single digit does this.
- The patent does not print the distance of the screen. For a screen at infinity the picture is 0.14
  to 0.54 mm in front of the printed image place. With the screen at about 1650 mm it is sharp at
  the printed place at both ends of the zoom, so this calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
