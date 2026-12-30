# Projection zoom lens, 11 elements, 13.65 to 21.9 mm, f/1.48 to 1.76

- lens: US9110277B2/example-5
- source: US9110277B2
- example: Example 5, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13.65 to 21.9
- f_number: 1.48 to 1.76
- half_field_deg: 31.7 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 11 elements
with 3 aspheric surfaces. The focal length is 13.65 to 21.9 mm at f/1.48 to 1.76, with a half field
of 31.7 to 21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d12 | d18 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.65 | 1.48 | 31.7 | 9.51 | 15.66 | 21.39 | 3.74 | 1.1 | 1700 |
| 2 | 17.7 | 1.62 | 25.3 | 10.38 | 5.65 | 11.74 | 11.96 | 11.36 | 2200 |
| 3 | 21.9 | 1.76 | 21 | 9.56 | 1 | 1 | 18.06 | 21.3 | 2700 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.358 | 2 | 1.6968 / 55.5 |  |
| 2 | 19.236 | d2 | air |  |
| 3 | 280.371 | 2 | 1.51633 / 64.2 |  |
| 4 | 32.791 | 0.1 | 1.5138 / 53.0 |  |
| 5 | 25.8 | 8.08 | air | asphere |
| 6 | 611.83 | 3.4 | 1.84666 / 23.8 |  |
| 7 | -144.093 | d7 | air |  |
| 8 | 35.619 | 1.5 | 1.80518 / 25.4 |  |
| 9 | 21.382 | 5.5 | 1.801 / 35.0 |  |
| 10 | 146.171 | d10 | air |  |
| 11 | 39.527 | 3.6 | 1.7432 / 49.3 | asphere |
| 12 | 93.672 | d12 | air |  |
| 13 | infinity | 7 | air | stop |
| 14 | -15.62 | 1.2 | 1.80518 / 25.4 |  |
| 15 | 61.281 | 4 | 1.58642 / 60.8 |  |
| 16 | -33.694 | 2.18 | air | asphere |
| 17 | -84.079 | 6.4 | 1.7432 / 49.3 |  |
| 18 | -20.156 | d18 | air |  |
| 19 | 46.235 | 5 | 1.6968 / 55.5 |  |
| 20 | -95.202 | 5.75 | air |  |
| 21 | infinity | 25.75 | 1.51633 / 64.2 | plane plate |
| 22 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.1003E-05 | -2.9904E-08 | 8.2811E-11 | -3.2507E-13 | 1.3138E-16 |
| 11 | 0 | 2.9365E-07 | 5.2679E-10 | 0 | 0 | 0 |
| 16 | 0 | 2.2311E-05 | 4.0812E-08 | -1.5E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.65 | mm | 0.273 | printed | Tables 17 to 20 |
| f_2 | focal length | position 2 | 17.7 | mm | 0.354 | printed | Tables 17 to 20 |
| f_3 | focal length | position 3 | 21.9 | mm | 0.438 | printed | Tables 17 to 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- Misprint corrected: the patent gives the third asphere for surface 18, the back of a glass lens.
  The picture is blurred with it there and sharp at all positions with the same numbers on surface
  16.
- The table was read by an AI from the text of the patent and traced before it was taken.
