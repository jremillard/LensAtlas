# Projection zoom lens, 14 elements, 18.51 to 29.64 mm, f/1.49 to 1.98

- lens: US10895719B2/example-2
- source: US10895719B2
- example: Example 2, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.51 to 29.64
- f_number: 1.49 to 1.98
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projector". It has 14
elements with 4 aspheric surfaces. The focal length is 18.51 to 29.64 mm at f/1.49 to 1.98. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1550 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.51 | 1.49 | not given | 13.384 | 33.534 | 2.873 | 5.832 | 1.83 | 0.5 |
| 2 | 29.64 | 1.98 | not given | 3.747 | 13.816 | 26.709 | 3.454 | 5.922 | 4.302 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.936 | 3.8 | 1.50942 / 55.88 | asphere |
| 2 | -35.909 | 0.4 | air | asphere |
| 3 | 81.7 | 2 | 1.497 / 81.54 |  |
| 4 | 22.983 | 12.4 | air |  |
| 5 | -31.218 | 1.2 | 1.497 / 81.54 |  |
| 6 | 118.382 | d6 | air |  |
| 7 | 176.013 | 10.15 | 1.834 / 37.16 |  |
| 8 | -29.894 | 1.3 | 1.84666 / 23.78 |  |
| 9 | -103.471 | 0.2 | air |  |
| 10 | 83.276 | 4.32 | 1.84666 / 23.78 |  |
| 11 | -298.531 | d11 | air |  |
| 12 | 63.555 | 5.58 | 1.7725 / 49.60 |  |
| 13 | -43.025 | 1.1 | 1.72825 / 28.46 |  |
| 14 | 1804.821 | d14 | air |  |
| 15 | -38.344 | 1 | 1.76182 / 26.52 |  |
| 16 | 75.191 | d16 | air |  |
| 17 | -217.035 | 4.36 | 1.7432 / 49.29 | asphere |
| 18 | -29.418 | d18 | air | asphere |
| 19 | -32.019 | 1.2 | 1.69895 / 30.13 |  |
| 20 | 34.78 | 7.55 | 1.497 / 81.54 |  |
| 21 | -41.769 | 0.2 | air |  |
| 22 | 87.938 | 4.85 | 1.80809 / 22.76 |  |
| 23 | -86.874 | d23 | air |  |
| 24 | 170.537 | 5.17 | 1.59522 / 67.74 |  |
| 25 | -55.33 | 5 | air |  |
| 26 | infinity | 28.82 | 1.5163 / 64.14 | plane plate |
| 27 | infinity | 6.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.43 | 1.814E-05 | -3.054E-08 | 4.119E-11 | -3.544E-14 | 2.399E-17 | -6.586E-21 |
| 2 | -8.549 | 1.763E-05 | -3.378E-08 | 4.712E-11 | -4.347E-14 | 3.962E-17 | -1.602E-20 |
| 17 | -2 | -1.502E-05 | -9.047E-10 | -8.308E-10 | 2.517E-12 | 1.44E-14 | -2.073E-16 |
| 18 | 0.552 | -4.714E-06 | -3.49E-09 | -4.13E-10 | -1.756E-12 | 3.115E-14 | -1.736E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.51 | mm | 0.074 | printed | Table 4 |
| f_2 | focal length | position 2 | 29.64 | mm | 0.119 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent does not print the distance of the screen. For a screen at infinity the picture is 0.14
  to 0.54 mm in front of the printed image place. With the screen at about 1550 mm it is sharp at
  the printed place at both ends of the zoom, so this calculated distance is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
