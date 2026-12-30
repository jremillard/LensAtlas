# Projection zoom lens, 12 elements, 18.21 to 29.11 mm, f/1.48 to 1.74

- lens: US11435565B2/example-2
- source: US11435565B2
- example: Example 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.21 to 29.11
- f_number: 1.48 to 1.74
- half_field_deg: 31.5 to 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 12 elements with 4 aspheric surfaces. The focal length is 18.21 to 29.11
mm at f/1.48 to 1.74, with a half field of 31.5 to 20.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d10 | d13 | d15 | d20 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.21 | 1.48 | 31.5 | 13.158 | 13.503 | 20.819 | 0.8 | 8.153 | 0.6 | 2000 |
| 2 | 29.11 | 1.74 | 20.7 | 4.431 | 0.8 | 19.451 | 15.35 | 8.443 | 8.558 | 2000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.353 | 3.8 | 1.5311 / 55.91 | asphere |
| 2 | -32.336 | 0.25 | air | asphere |
| 3 | 138.17 | 1.6 | 1.48749 / 70.24 |  |
| 4 | 23.655 | 9.717 | air |  |
| 5 | -47.03 | 1.2 | 1.497 / 81.55 |  |
| 6 | 48.1 | d6 | air |  |
| 7 | 90.93 | 4.33 | 1.834 / 37.16 |  |
| 8 | -131.34 | d8 | air |  |
| 9 | 53.8 | 4 | 1.51633 / 64.14 |  |
| 10 | -445 | d10 | air |  |
| 11 | 54.53 | 7.4 | 1.53775 / 74.7 |  |
| 12 | -27.31 | 1.3 | 1.8061 / 33.27 |  |
| 13 | -42.38 | d13 | air |  |
| 14 | 39.94 | 1.9 | 1.80625 / 40.91 | asphere |
| 15 | 18.755 | d15 | air | asphere |
| 16 | -18.175 | 1.1 | 1.72047 / 34.71 |  |
| 17 | 85.86 | 8.2 | 1.497 / 81.55 |  |
| 18 | -23.02 | 0.15 | air |  |
| 19 | 358.6 | 6.47 | 1.7432 / 49.34 |  |
| 20 | -33.52 | d20 | air |  |
| 21 | 42.6 | 8.55 | 1.48749 / 70.24 |  |
| 22 | -472.2 | 2 | air |  |
| 23 | infinity | 28 | 1.5168 / 64.2 | plane plate |
| 24 | infinity | 10.628 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.1744 | 2.75917E-05 | -5.26305E-08 | 9.58178E-11 | -7.52712E-14 | -1.4922E-17 | 7.11413E-20 |
| 2 | 0.243 | 4.92342E-05 | -8.32432E-08 | 1.54424E-10 | -1.01681E-13 | -1.02493E-16 | 2.36925E-19 |
| 14 | 0 | -1.02509E-04 | 3.86744E-07 | 2.52239E-10 | -1.44688E-11 | 5.82186E-14 | -2.64717E-17 |
| 15 | 0 | -1.15327E-04 | 4.05831E-07 | 1.15118E-09 | -3.32133E-11 | 1.84162E-13 | -3.27692E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.21 | mm | 0.0728 | printed | Table 8 |
| f_2 | focal length | position 2 | 29.11 | mm | 0.116 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The table was read by an AI from the text of the patent and traced before it was taken.
