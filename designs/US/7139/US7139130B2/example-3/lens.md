# Zoom lens, 13 elements, 5.9984 to 69.758 mm, f/2.874 to 2.822

- lens: US7139130B2/example-3
- source: US7139130B2
- example: Numerical example 3, tables 10 to 12 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9984 to 69.758
- f_number: 2.874 to 2.822
- half_field_deg: 32.493 to 2.917
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and optical
apparatus using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 5.9984 to
69.758 mm at f/2.874 to 2.822, with a half field of 32.493 to 2.917 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.9984 | 2.874 | 32.493 | 0.7 | 35.55 | 10.433 | 2 | 3.674182 |
| 2 | 33.357 | 2.888 | 6.106 | 27.714 | 8.536 | 4.389 | 8.045 | 3.671919 |
| 3 | 69.758 | 2.822 | 2.917 | 34.15 | 2.1 | 8.251 | 4.183 | 3.672256 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.727 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 38.056 | 7.8 | 1.4565 / 90.3 | element 2 |
| 3 | -389.481 | 0.15 | air |  |
| 4 | 35.815 | 4.7 | 1.7725 / 49.6 | element 3 |
| 5 | 109.932 | d5 | air |  |
| 6 | 109.932 | 0.7 | 1.835 / 42.7 | element 4 |
| 7 | 8.132 | 4.8 | air |  |
| 8 | -29 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | -500 | 0.26 | air |  |
| 10 | 33.603 | 2.8 | 1.84666 / 23.8 | element 6 |
| 11 | -28.488 | 1.25 | 1.60602 / 57.5 | element 7 |
| 12 | 43 | d12 | air | asphere |
| 13 | infinity | 1.7 | air | stop |
| 14 | 13.825 | 1.8 | 1.72916 / 54.7 | element 8 |
| 15 | 749.774 | 4.56 | air |  |
| 16 | 14.65 | 1.9 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -700 | 0.7 | 1.84666 / 23.8 | element 10 |
| 18 | 12.467 | d18 | air |  |
| 19 | 17.145 | 2.45 | 1.6968 / 55.5 | element 11 |
| 20 | -16.344 | 1.2 | 1.835 / 42.7 | element 12 |
| 21 | 200 | 2.15 | 1.5145 / 63.1 | element 13 |
| 22 | -38.056 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.15595E-05 | -3.16042E-09 | 1.009E-10 | -6.29871E-10 | -1.5038E-12 | 7.22389E-13 | -1.15777E-14 |
| 16 | -3.06222 | 4.21327E-06 | -4.47096E-07 | 3.80739E-08 | -1.36889E-08 | 4.95837E-10 | 3.0449E-11 | -1.56635E-12 |
| 22 | 0 | 6.48865E-05 | -2.30334E-06 | 4.61871E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9984 | mm | 0.024 | printed | Numerical example 3, tables 10 to 12 in text.md |
| f_2 | focal length | position 2 | 33.357 | mm | 0.133 | printed | Numerical example 3, tables 10 to 12 in text.md |
| f_3 | focal length | position 3 | 69.758 | mm | 0.279 | printed | Numerical example 3, tables 10 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
