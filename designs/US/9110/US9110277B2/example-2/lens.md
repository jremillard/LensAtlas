# Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.72

- lens: US9110277B2/example-2
- source: US9110277B2
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 14.37 to 17.24
- f_number: 1.58 to 1.72
- half_field_deg: 30.5 to 25.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 9 elements with
4 aspheric surfaces. The focal length is 14.37 to 17.24 mm at f/1.58 to 1.72, with a half field of
30.5 to 25.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d14 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.37 | 1.58 | 30.5 | 8.65 | 10.84 | 11.76 | 1 | 1800 |
| 2 | 15.8 | 1.64 | 27.8 | 8.43 | 6.11 | 13.35 | 4.23 | 1800 |
| 3 | 17.24 | 1.72 | 25.7 | 8.79 | 1.5 | 14.25 | 7.85 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1579.866 | 1.5 | 1.51633 / 64.1 |  |
| 2 | 18.369 | d2 | air |  |
| 3 | 126.692 | 2 | 1.53116 / 56.0 | asphere |
| 4 | 21.315 | 5.34 | air | asphere |
| 5 | 135.807 | 4.5 | 1.80518 / 25.4 |  |
| 6 | -70.941 | d6 | air |  |
| 7 | 29.531 | 5.6 | 1.51633 / 64.1 |  |
| 8 | -102.428 | d8 | air |  |
| 9 | infinity | 4.8 | air | stop |
| 10 | -16.75 | 8 | 1.72825 / 28.5 |  |
| 11 | 43.545 | 8 | 1.51633 / 64.1 |  |
| 12 | -24.464 | 0.16 | air |  |
| 13 | 47.483 | 5.6 | 1.51633 / 64.1 |  |
| 14 | -47.483 | d14 | air |  |
| 15 | -2821.897 | 3.4 | 1.53116 / 56.0 | asphere |
| 16 | -40.786 | 2.5 | air | asphere |
| 17 | -36.443 | 4 | 1.51633 / 64.1 |  |
| 18 | -24.428 | 6 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.2 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -6.7668E-06 | 0 | 0 | 0 |
| 4 | 0 | -4.3652E-05 | -3.1832E-08 | 7.5513E-11 | -3.7611E-13 |
| 15 | 0 | -1.2688E-05 | 0 | 0 | 0 |
| 16 | -1 | 7.7793E-06 | 5.4567E-09 | 2.3541E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.37 | mm | 0.287 | printed | Tables 5 to 8 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.316 | printed | Tables 5 to 8 |
| f_3 | focal length | position 3 | 17.24 | mm | 0.345 | printed | Tables 5 to 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
