# Projection zoom lens, 16 elements, 17.08 to 22.19 mm, f/2.6

- lens: US9791679B2/example-1
- source: US9791679B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 17.08 to 22.19
- f_number: 2.6
- half_field_deg: 38.3 to 31.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Imaging optical system for forming high-definition
image and image projection apparatus having the same". It has 16 elements with 2 aspheric surfaces.
The focal length is 17.08 to 22.19 mm at f/2.6, with a half field of 38.3 to 31.3 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d13 | d15 | d16 | d19 | d22 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.08 | 2.6 | 38.3 | 11.408 | 4.782 | 69.813 | 2.119 | 15.154 | 9.534 | 2.952 | 3.305 | 2.682 | 1534 |
| 2 | 22.19 | 2.6 | 31.3 | 11.408 | 4.782 | 34.732 | 16.867 | 26.6 | 1.516 | 4.079 | 4.078 | 17.688 | 1534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.392 | 4.2 | 1.51633 / 64.14 | asphere |
| 2 | 62.856 | 17 | air |  |
| 3 | 55.879 | 2.6 | 1.713 / 53.87 | asphere |
| 4 | 26.747 | 15.6 | air |  |
| 5 | -46.171 | 2 | 1.497 / 81.54 |  |
| 6 | 52.34 | d6 | air |  |
| 7 | -150.6 | 2 | 1.744 / 44.79 |  |
| 8 | 346.851 | d8 | air |  |
| 9 | 99.287 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 56.193 | 11.5 | 1.673 / 38.15 |  |
| 11 | -56.193 | d11 | air |  |
| 12 | 71.947 | 3.3 | 1.58913 / 61.13 |  |
| 13 | 141.375 | d13 | air |  |
| 14 | 80.94 | 3.55 | 1.80518 / 25.46 |  |
| 15 | -5606.356 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 368.763 | 3.7 | 1.51633 / 64.14 |  |
| 18 | -38.62 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -63.551 | d19 | air |  |
| 20 | -155.343 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 28.776 | 5.9 | 1.51633 / 64.14 |  |
| 22 | -41.875 | d22 | air |  |
| 23 | -24.146 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 96.004 | 5.75 | 1.51633 / 64.14 |  |
| 25 | -41.868 | 1.3 | air |  |
| 26 | 562.451 | 8.75 | 1.497 / 81.54 |  |
| 27 | -29.109 | d27 | air |  |
| 28 | 93.214 | 5 | 1.8081 / 22.76 |  |
| 29 | -196.899 | 4.39 | air |  |
| 30 | infinity | 38.7 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 3 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.7472E-06 | -8.7665E-10 | 6.1503E-13 | -2.654E-16 | 7.6837E-20 |
| 3 | 0 | -2.1302E-06 | -5.751E-11 | 1.4584E-12 | -1.1279E-15 | -2.5667E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.08 | mm | 0.0683 | printed | Table 1 |
| f_2 | focal length | position 2 | 22.19 | mm | 0.0888 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3 has aspheric terms in the table, but no mark of an aspheric surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
