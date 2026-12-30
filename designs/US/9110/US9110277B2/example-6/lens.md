# Projection zoom lens, 8 elements, 13.83 to 22.19 mm, f/1.49 to 2.01

- lens: US9110277B2/example-6
- source: US9110277B2
- example: Example 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.83 to 22.19
- f_number: 1.49 to 2.01
- half_field_deg: 31.6 to 20.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 8 elements with
4 aspheric surfaces. The focal length is 13.83 to 22.19 mm at f/1.49 to 2.01, with a half field of
31.6 to 20.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d8 | d14 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.83 | 1.49 | 31.6 | 7.79 | 38.65 | 15.77 | 11.86 | 1.1 | 1700 |
| 2 | 17.94 | 1.73 | 25.2 | 7.35 | 32.11 | 8.3 | 13.9 | 13.12 | 2200 |
| 3 | 22.19 | 2.01 | 20.8 | 4.28 | 30.53 | 1 | 15.42 | 23.34 | 2700 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 2 | 1.51633 / 64.1 |  |
| 2 | 26.388 | d2 | air |  |
| 3 | 38.298 | 3 | 1.53116 / 56.0 | asphere |
| 4 | 18.037 | d4 | air | asphere |
| 5 | 46.694 | 3.5 | 1.60737 / 27.0 | asphere |
| 6 | 107.516 | d6 | air |  |
| 7 | 36.813 | 4.92 | 1.7432 / 49.3 |  |
| 8 | -340.218 | d8 | air |  |
| 9 | infinity | 5.57 | air | stop |
| 10 | -31.971 | 1.9 | 1.84666 / 23.8 |  |
| 11 | 37.694 | 6.22 | 1.58913 / 61.1 |  |
| 12 | -107.95 | 3.46 | air | asphere |
| 13 | -74.233 | 4.28 | 1.58913 / 61.1 |  |
| 14 | -22.807 | d14 | air |  |
| 15 | 33.873 | 5.2 | 1.58913 / 61.1 |  |
| 16 | -181.255 | 5.75 | air |  |
| 17 | infinity | 25.75 | 1.51633 / 64.1 | plane plate |
| 18 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.0258E-05 | -6.0588E-08 | 9.3752E-11 | 0 | 0 |
| 4 | 0 | -2.179E-06 | -8.6276E-08 | -2.3525E-10 | 1.3339E-12 | -3.334E-15 |
| 5 | 0 | -1.8678E-06 | -7.7625E-10 | 0 | 0 | 0 |
| 12 | 7.3638 | 1.8664E-05 | 1.1791E-08 | -5.7228E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.83 | mm | 0.277 | printed | Tables 21 to 24 |
| f_2 | focal length | position 2 | 17.94 | mm | 0.359 | printed | Tables 21 to 24 |
| f_3 | focal length | position 3 | 22.19 | mm | 0.444 | printed | Tables 21 to 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
