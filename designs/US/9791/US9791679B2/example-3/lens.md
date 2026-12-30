# Projection zoom lens, 16 elements, 21.3 to 31.95 mm, f/2.7

- lens: US9791679B2/example-3
- source: US9791679B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 21.3 to 31.95
- f_number: 2.7
- half_field_deg: 32.4 to 23
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Imaging optical system for forming high-definition
image and image projection apparatus having the same". It has 16 elements with 2 aspheric surfaces.
The focal length is 21.3 to 31.95 mm at f/2.7, with a half field of 32.4 to 23 degrees. The table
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
| 1 | 21.3 | 2.7 | 32.4 | 11.352 | 5.397 | 57.156 | 4.292 | 1 | 17.696 | 2 | 4.417 | 2.54 | 1960 |
| 2 | 31.95 | 2.7 | 23 | 11.352 | 5.397 | 10 | 24.529 | 16.821 | 1.5 | 6.332 | 6.226 | 23.691 | 1960 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.095 | 3.5 | 1.651 / 56.16 | asphere |
| 2 | 47.693 | 4.96 | air |  |
| 3 | 41.26 | 3 | 1.7725 / 49.60 | asphere |
| 4 | 24.49 | 10.82 | air |  |
| 5 | -46.081 | 2 | 1.497 / 81.54 |  |
| 6 | 62.271 | d6 | air |  |
| 7 | -230.163 | 1.8 | 1.744 / 44.79 |  |
| 8 | 416.921 | d8 | air |  |
| 9 | 124.309 | 2 | 1.92286 / 20.88 |  |
| 10 | 61.389 | 8.71 | 1.72047 / 34.71 |  |
| 11 | -62.631 | d11 | air |  |
| 12 | 64.34 | 4.47 | 1.48749 / 70.24 |  |
| 13 | 321.713 | d13 | air |  |
| 14 | 82.853 | 4 | 1.8081 / 22.76 |  |
| 15 | -11000 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | -2886.335 | 5 | 1.51633 / 64.14 |  |
| 18 | -28.651 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -43.676 | d19 | air |  |
| 20 | -456.978 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 25.767 | 6.3 | 1.51633 / 64.14 |  |
| 22 | -91.896 | d22 | air |  |
| 23 | -25.866 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 76.16 | 7 | 1.53775 / 74.70 |  |
| 25 | -40.178 | 1 | air |  |
| 26 | 218.94 | 10.8 | 1.497 / 81.54 |  |
| 27 | -32.948 | d27 | air |  |
| 28 | 94.252 | 5 | 1.92286 / 20.88 |  |
| 29 | -714.256 | 3.4 | air |  |
| 30 | infinity | 36 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 2 | air |  |
| 32 | infinity | 18 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 13.18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.9547E-06 | -6.9875E-09 | 9.7423E-12 | -6.5271E-15 | 4.1138E-18 |
| 3 | 0 | -8.1377E-06 | 1.057E-09 | 8.1343E-12 | -3.3387E-14 | 3.2109E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.3 | mm | 0.0852 | printed | Table 3 |
| f_2 | focal length | position 2 | 31.95 | mm | 0.128 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
