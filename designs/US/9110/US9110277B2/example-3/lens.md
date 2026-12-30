# Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.7

- lens: US9110277B2/example-3
- source: US9110277B2
- example: Example 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 14.37 to 17.24
- f_number: 1.58 to 1.7
- half_field_deg: 30.5 to 26.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 9 elements with
4 aspheric surfaces. The focal length is 14.37 to 17.24 mm at f/1.58 to 1.7, with a half field of
30.5 to 26.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d16 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.37 | 1.58 | 30.5 | 7.41 | 10.91 | 12.04 | 1 | 1800 |
| 2 | 15.8 | 1.64 | 28.1 | 7.64 | 5.36 | 13.08 | 4.95 | 1800 |
| 3 | 17.24 | 1.7 | 26.2 | 7.33 | 1.5 | 13.8 | 8.69 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.286 | 1.5 | 1.51633 / 64.1 |  |
| 2 | 17.588 | d2 | air |  |
| 3 | 64.947 | 2 | 1.53116 / 56.0 | asphere |
| 4 | 16.122 | 14.37 | air | asphere |
| 5 | 47.467 | 3.2 | 1.80518 / 25.4 |  |
| 6 | 185.065 | d6 | air |  |
| 7 | 42.687 | 3.6 | 1.72 / 50.2 |  |
| 8 | -121.438 | d8 | air |  |
| 9 | infinity | 5.58 | air | stop |
| 10 | -22.3 | 3.5 | 1.51633 / 64.1 |  |
| 11 | -17.476 | 1.2 | 1.84666 / 23.8 |  |
| 12 | 282.531 | 3.57 | air |  |
| 13 | 52.195 | 5.2 | 1.58913 / 61.1 |  |
| 14 | -29.56 | 5.29 | air |  |
| 15 | -837.657 | 3.4 | 1.53116 / 56.0 | asphere |
| 16 | -47.831 | d16 | air | asphere |
| 17 | 33.336 | 4.6 | 1.51633 / 64.1 |  |
| 18 | -116.582 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -3.4529E-06 | -2.1519E-09 | 0 | 0 |
| 4 | 0 | -4.2637E-05 | -1.3813E-07 | 3.0798E-10 | -2.3358E-12 |
| 15 | -1 | 9.103E-06 | 9.7872E-08 | 8.688E-11 | -3.0883E-13 |
| 16 | -20.2023 | 1.1758E-06 | 1.779E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.37 | mm | 0.287 | printed | Tables 9 to 12 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.316 | printed | Tables 9 to 12 |
| f_3 | focal length | position 3 | 17.24 | mm | 0.345 | printed | Tables 9 to 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
