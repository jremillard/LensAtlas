# Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.75

- lens: US10156708B2/example-1
- source: US10156708B2
- example: Example 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.75
- half_field_deg: 30.14 to 27.21
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 9 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.75, with a half field of 30.14 to 27.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.6 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | object distance |
|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 30.14 | 16.611 | 1 | 1800 |
| 2 | not given | not given | not given | 10.701 | 3.725 | 1800 |
| 3 | 20.28 | 1.75 | 27.21 | 5.775 | 6.45 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.448 | 1.8 | 1.7432 / 49.34 |  |
| 2 | 20.351 | 2 | air |  |
| 3 | 25 | 2.2 | 1.53116 / 56.04 | asphere |
| 4 | 14.793 | 11.499 | air | asphere |
| 5 | 36.861 | 3 | 1.7552 / 27.51 |  |
| 6 | 83.782 | d6 | air |  |
| 7 | 21.576 | 4.6 | 1.697 / 48.52 |  |
| 8 | 1225.821 | 8.025 | air |  |
| 9 | infinity | 3.6 | air | stop |
| 10 | -29.533 | 1.3 | 1.83441 / 37.28 | asphere |
| 11 | 864.058 | 2.281 | air | asphere |
| 12 | -16.99 | 1 | 1.74 / 28.30 |  |
| 13 | 40.805 | 6.2 | 1.59522 / 67.73 |  |
| 14 | -19.406 | 0.2 | air |  |
| 15 | 139.432 | 7 | 1.62041 / 60.29 |  |
| 16 | -23.349 | d16 | air |  |
| 17 | 46.927 | 3.6 | 1.56384 / 60.67 |  |
| 18 | -375.789 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.2813E-05 | 0 | 0 | 0 |
| 4 | -0.157 | -5.6884E-05 | -1.5082E-07 | 4.6246E-10 | -2.6102E-12 |
| 10 | -7.4112 | 4.026E-05 | -1.1765E-06 | 5.8088E-09 | 0 |
| 11 | 0 | 1.3009E-04 | -1.0703E-06 | 5.1539E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 1 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is about 1 % shorter than the printed range, which is the same in all examples
  and rounded; the lens is sharp as tabulated.
- The table was read by an AI from the text of the patent and traced before it was taken.
