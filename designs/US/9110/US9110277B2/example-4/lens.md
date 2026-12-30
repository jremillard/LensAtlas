# Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.72

- lens: US9110277B2/example-4
- source: US9110277B2
- example: Example 4, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 14.37 to 17.24
- f_number: 1.58 to 1.72
- half_field_deg: 30.5 to 25.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 9 elements with
4 aspheric surfaces. The focal length is 14.37 to 17.24 mm at f/1.58 to 1.72, with a half field of
30.5 to 25.9 degrees. The table gives 3 positions.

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
| 1 | 14.37 | 1.58 | 30.5 | 7.62 | 10.29 | 14.78 | 1 | 1800 |
| 2 | 15.8 | 1.63 | 27.9 | 6.69 | 6.09 | 16.32 | 4.33 | 1800 |
| 3 | 17.24 | 1.72 | 25.9 | 6.85 | 1.5 | 17.05 | 8.27 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.661 | 1.5 | 1.51633 / 64.1 |  |
| 2 | 15.71 | d2 | air |  |
| 3 | 63.354 | 2 | 1.53116 / 56.0 | asphere |
| 4 | 16.412 | 10.92 | air | asphere |
| 5 | 26.397 | 3.6 | 1.60737 / 27.0 | asphere |
| 6 | 75.599 | d6 | air |  |
| 7 | 33.612 | 5.5 | 1.51633 / 64.1 |  |
| 8 | -69.522 | d8 | air |  |
| 9 | infinity | 5.58 | air | stop |
| 10 | -25.036 | 4.15 | 1.58913 / 61.1 | asphere |
| 11 | -16.786 | 1.2 | 1.84666 / 23.8 |  |
| 12 | 306.451 | 3.63 | air |  |
| 13 | -185.652 | 5.6 | 1.65844 / 50.9 |  |
| 14 | -20.366 | 2.1 | air |  |
| 15 | -68.197 | 3.4 | 1.51633 / 64.1 |  |
| 16 | -29.072 | d16 | air |  |
| 17 | 32.196 | 5 | 1.51633 / 64.1 |  |
| 18 | -236.95 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -9.949E-07 | 0 | 0 | 0 |
| 4 | 0 | -5.7861E-05 | -1.4664E-07 | 4.4497E-10 | -2.937E-12 |
| 5 | 0 | -1.2189E-05 | -6.5361E-09 | 0 | 0 |
| 10 | 0 | -4.7803E-05 | -1.2278E-07 | 2.3968E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.37 | mm | 0.287 | printed | Tables 13 to 16 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.316 | printed | Tables 13 to 16 |
| f_3 | focal length | position 3 | 17.24 | mm | 0.345 | printed | Tables 13 to 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
