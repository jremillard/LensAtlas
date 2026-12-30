# Projection zoom lens, 15 elements, 22.48 to 54.4 mm, f/2.02 to 2.73

- lens: US12656588B2/example-9
- source: US12656588B2
- example: Example 9, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.48 to 54.4
- f_number: 2.02 to 2.73
- half_field_deg: 37.22 to 17.18
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 15
elements with 3 aspheric surfaces. The focal length is 22.48 to 54.4 mm at f/2.02 to 2.73, with a
half field of 37.22 to 17.18 degrees. The table gives 2 positions.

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
| 1 | 22.48 | 2.02 | 37.22 | 34.97 | 27.429 | 2.637 | 14.357 | 1 | 0.8 |
| 2 | 54.4 | 2.73 | 17.18 | 3.712 | 1 | 29.424 | 3.896 | 15 | 28.161 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.254 | 5.6 | 1.61 / 59.74 |  |
| 2 | 32.958 | 2.178 | air |  |
| 3 | 17.9 | 3 | 1.535 / 55.71 | asphere |
| 4 | 13.819 | 18.288 | air | asphere |
| 5 | -95.156 | 2 | 1.497 / 81.55 |  |
| 6 | 79.901 | d6 | air |  |
| 7 | 189.148 | 3.735 | 1.7515 / 30.87 |  |
| 8 | -993.547 | 0.8 | air |  |
| 9 | 80.702 | 10.271 | 1.7685 / 39.44 |  |
| 10 | -52.087 | 1.2 | 1.7762 / 23.86 |  |
| 11 | -168.904 | d11 | air |  |
| 12 | 43.353 | 7.073 | 1.497 / 81.55 |  |
| 13 | -242.963 | d13 | air |  |
| 14 | -54.571 | 1.5 | 1.5482 / 69.89 |  |
| 15 | 39.536 | d15 | air |  |
| 16 | -27.471 | 1.4 | 1.5831 / 59.39 | asphere |
| 17 | -37.612 | 0.436 | air |  |
| 18 | 1970.747 | 1.2 | 1.7395 / 29.07 |  |
| 19 | 59.286 | 5.937 | 1.497 / 81.55 |  |
| 20 | -26.069 | d20 | air |  |
| 21 | -37.518 | 1.2 | 1.7673 / 24.21 |  |
| 22 | 50.454 | 5.436 | 1.497 / 81.55 |  |
| 23 | -117.153 | 0.5 | air |  |
| 24 | 153.15 | 7.349 | 1.7546 / 25.12 |  |
| 25 | -39.987 | d25 | air |  |
| 26 | 54.48 | 5.807 | 1.497 / 81.55 |  |
| 27 | -1037.188 | 5.1 | air |  |
| 28 | infinity | 35.54 | 1.5168 / 64.20 | plane plate |
| 29 | infinity | 10.36 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.983 | -2.878768E-05 | 3.205886E-08 | -2.237895E-11 | 9.727985E-15 | -3.702736E-18 | -2.17133E-21 | 2.479903E-24 | 1.342193E-26 | -1.597831E-29 |
| 4 | -0.884 | -3.945656E-05 | 3.96974E-08 | -3.344213E-11 | 1.038922E-14 | -5.244096E-18 | 1.550085E-20 | 2.339581E-23 | -6.338022E-26 | 1.081227E-29 |
| 16 | 1.01 | -1.780601E-06 | 3.916756E-10 | 2.053676E-10 | -5.221844E-12 | 4.665867E-14 | -1.367594E-16 | 9.456911E-29 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.48 | mm | 0.0899 | printed | Table 90 |
| f_2 | focal length | position 2 | 54.4 | mm | 0.218 | printed | Table 90 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface N here is surface N+1 of the patent, which counts the screen as surface 1.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
