# Projection zoom lens, 18 elements, 36.97 to 51.76 mm, f/2.36 to 2.81

- lens: US9740086B2/example-2
- source: US9740086B2
- example: Example 2, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.97 to 51.76
- f_number: 2.36 to 2.81
- half_field_deg: 42.1 to 32.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Wide field angle projection system and
projection-type image display apparatus". It has 18 elements with 2 aspheric surfaces. The focal
length is 36.97 to 51.76 mm at f/2.36 to 2.81, with a half field of 42.1 to 32.8 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 | d20 | d28 | d34 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.97 | 2.36 | 42.1 | 10.44 | 60.34 | 87.99 | 25.24 | 25.45 | 0.8 | 20.74 | 3800 |
| 2 | 51.76 | 2.81 | 32.8 | 10.44 | 51.56 | 20.13 | 49.46 | 29.72 | 16.57 | 53.12 | 3800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.903 | 9.831 | 1.51633 / 64.1 |  |
| 2 | 824.405 | 0.3 | air |  |
| 3 | 115.496 | 5 | 1.53116 / 56.0 | asphere |
| 4 | 77.261 | d4 | air | asphere |
| 5 | 95.179 | 4 | 1.84666 / 23.8 |  |
| 6 | 50.328 | 23.665 | air |  |
| 7 | 243.429 | 3.5 | 1.497 / 81.5 |  |
| 8 | 66.732 | 21.269 | air |  |
| 9 | -112.297 | 3.406 | 1.497 / 81.5 |  |
| 10 | 122.34 | 0.3 | air |  |
| 11 | 97.275 | 15.718 | 1.51633 / 64.1 |  |
| 12 | -1587.133 | d12 | air |  |
| 13 | 1045.186 | 9.462 | 1.84666 / 23.8 |  |
| 14 | -266.623 | d14 | air |  |
| 15 | 114.13 | 6.654 | 1.72342 / 38.0 |  |
| 16 | 193.518 | d16 | air |  |
| 17 | 107.363 | 11.867 | 1.48749 / 70.2 |  |
| 18 | -2063.836 | 9.461 | air |  |
| 19 | 102.099 | 2 | 1.437 / 95.1 |  |
| 20 | 60.41 | d20 | air |  |
| 21 | -61.405 | 2.6 | 1.90366 / 31.3 |  |
| 22 | 497.281 | 0.553 | air |  |
| 23 | 191.826 | 12.598 | 1.8061 / 33.3 |  |
| 24 | -81.723 | 0.3 | air |  |
| 25 | 576.709 | 12.884 | 1.497 / 81.5 |  |
| 26 | -60.667 | 2.348 | air |  |
| 27 | -55.506 | 2 | 1.8061 / 33.3 |  |
| 28 | -90.596 | d28 | air |  |
| 29 | 149.435 | 15.037 | 1.437 / 95.1 |  |
| 30 | -75.273 | 0.705 | air |  |
| 31 | -80.93 | 2.8 | 1.8061 / 33.3 |  |
| 32 | 93.487 | 1.707 | air |  |
| 33 | 101.035 | 15.272 | 1.437 / 95.1 |  |
| 34 | -116.868 | d34 | air |  |
| 35 | 229.335 | 8.8 | 1.80809 / 22.8 |  |
| 36 | -334.289 | 10 | air |  |
| 37 | infinity | 80 | 1.5168 / 64.2 | plane plate |
| 38 | infinity | 22.673 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.922 | 3.4318E-07 | -3.42135E-11 | -1.99977E-15 | -5.61782E-19 | 2.58965E-22 | -6.22135E-26 | 3.89558E-30 |
| 4 | -0.482 | 2.22953E-07 | -9.09683E-11 | 3.44928E-14 | -2.86408E-17 | 8.87723E-21 | -1.40945E-24 | 9.21829E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.97 | mm | 0.148 | printed | Table 5 |
| f_2 | focal length | position 2 | 51.76 | mm | 0.207 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index of surface 9 as 1.46700. This is a misprint for 1.49700: the Abbe
  number 81.5 belongs to that glass, which the same table uses three more times, and only with it do
  the focal lengths (36.97 and 51.76 mm) and the image distance agree and the image is sharp.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
