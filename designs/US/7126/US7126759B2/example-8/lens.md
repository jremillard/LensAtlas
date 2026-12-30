# Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-8
- source: US7126759B2
- example: Example 8, table 8 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.68 to 15.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.68 to
15.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.68 | 44.2026 | 1.35 | 18.0227 | 38.59991 |
| 2 | 33.8 | 2.89 | 23.43 | 13.4639 | 19.4837 | 11.5262 | 40.30147 |
| 3 | 53.4 | 2.89 | 15.39 | 1.75 | 33.7771 | 2.6344 | 47.36123 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.4857 | 2 | 1.56907 / 71.31 | element 1 |
| 2 | 23.1237 | 12.5909 | air |  |
| 3 | 1676.3197 | 2 | 1.796681 / 45.37 | element 2 |
| 4 | 37.3077 | 5.6615 | air | asphere |
| 5 | 79.7028 | 3.3257 | 1.80518 / 25.43 | element 3 |
| 6 | 1620.6953 | d6 | air |  |
| 7 | 134.8418 | 5 | 1.6779 / 55.34 | element 4, asphere |
| 8 | -102.4648 | 0.1 | air |  |
| 9 | 125.7885 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 33.4567 | 7 | 1.618 / 63.38 | element 6 |
| 11 | -2913.5812 | 5.5422 | air |  |
| 12 | 53.4429 | 6 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -123.9664 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 152.1655 | 4 | 1.84666 / 23.78 | element 8 |
| 16 | -31.2559 | 1 | 1.804 / 46.58 | element 9 |
| 17 | 104.9708 | 1.8127 | air |  |
| 18 | -39.8203 | 1 | 1.804 / 46.58 | element 10 |
| 19 | 91.7813 | d19 | air |  |
| 20 | -530.1722 | 4.975 | 1.618 / 63.38 | element 11 |
| 21 | -31.9506 | 1.7123 | air |  |
| 22 | 193.3336 | 3 | 1.518601 / 69.98 | element 12 |
| 23 | -83.1397 | 0.1 | air |  |
| 24 | 58.3456 | 5.0292 | 1.518601 / 69.98 | element 13 |
| 25 | -31.3537 | 1 | 1.84666 / 23.78 | element 14 |
| 26 | -447.5858 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | -5.3648E-06 | -1.7129E-09 | 4.221E-12 | -2.1305E-14 | 1.6581E-17 |
| 7 | 0 | -2.1499E-06 | 2.7018E-09 | -1.0015E-12 | 0 | 0 |
| 12 | 0 | 1.6536E-06 | -2.6751E-09 | 2.4772E-12 | -3.019E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 8, table 8 in text.md |
| f_2 | focal length | position 2 | 33.8 | mm | 0.135 | printed | Example 8, table 8 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
