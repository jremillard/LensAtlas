# Zoom lens, 17 elements, 9.1 to 36 mm, f/2.04 to 2.599

- lens: US6414799B1/example-5
- source: US6414799B1
- example: Example 5 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.1 to 36
- f_number: 2.04 to 2.599
- half_field_deg: 34.2 to 9.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 9.1 to 36 mm at f/2.04 to
2.599, with a half field of 34.2 to 9.3 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.1 | 2.04 | 34.2 | 1 | 28.776 | 12.684 | 7.079 | 1.5 | 1.29 |
| 2 | 18.1 | 2.093 | 18.1 | 18.485 | 11.291 | 10.109 | 6.944 | 4.21 | 1.29 |
| 3 | 36 | 2.599 | 9.3 | 28.276 | 1.5 | 1.5 | 11.499 | 8.264 | 1.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.8001 | 2.5 | 1.84666 / 23.78 | element 1 |
| 2 | 40.6745 | 7.4149 | 1.618 / 63.33 | element 2 |
| 3 | 143.8004 | 0.15 | air |  |
| 4 | 49.8669 | 5.5102 | 1.60311 / 60.64 | element 3 |
| 5 | 149.0443 | d5 | air |  |
| 6 | 94.2557 | 1.9 | 1.7725 / 49.6 | element 4 |
| 7 | 12.6362 | 6.4931 | air |  |
| 8 | -58.7764 | 1.2804 | 1.68893 / 31.07 | element 5 |
| 9 | 33.0926 | 2.9913 | air | asphere |
| 10 | 68.397 | 1.3 | 1.48749 / 70.21 | element 6 |
| 11 | 24.101 | 4.1942 | 1.84666 / 23.78 | element 7 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 51.3225 | 2.7711 | 1.68893 / 31.07 | element 8, asphere |
| 15 | -90.324 | 2.0186 | air |  |
| 16 | 28.0506 | 3.1787 | 1.6935 / 53.2 | element 9 |
| 17 | -2636.8632 | 0.15 | air |  |
| 18 | 39.1864 | 1.1258 | 1.80518 / 25.42 | element 10 |
| 19 | 19.3955 | d19 | air |  |
| 20 | -12.9017 | 1.1 | 1.80518 / 25.42 | element 11 |
| 21 | -80.1346 | 3.2462 | 1.618 / 63.33 | element 12 |
| 22 | -16.4092 | 0.15 | air |  |
| 23 | 107.9466 | 3.4803 | 1.618 / 63.33 | element 13 |
| 24 | -24.786 | 0.15 | air |  |
| 25 | -1955.5129 | 2.2026 | 1.6935 / 53.2 | element 14, asphere |
| 26 | -56.6045 | d26 | air |  |
| 27 | infinity | 24 | 1.51633 / 64.14 | element 15 |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 1.57 | 1.54771 / 62.84 | element 16 |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.8 | 1.523 / 55 | element 17 |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.2364E-05 | -1.4056E-08 | -5.713E-11 | 0 |
| 14 | 0 | -5.5129E-06 | 6.5311E-09 | 5.0873E-11 | 6.355E-13 |
| 25 | 0 | -1.1733E-05 | -6.9855E-10 | -1.0064E-10 | 2.3018E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.1 | mm | 0.0364 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.29 | mm | 0.02 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 18.1 | mm | 0.0724 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.29 | mm | 0.02 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1.29 | mm | 0.02 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US6646814B2 prints the same example; the two texts were compared digit by digit.
- The patent prints L = 1.290 for the distance from the last surface to the image; the table gives
  this at all three positions.
- US6646814B2 prints A4 = 4.1733e-5 for surface 25. This is a misprint for -1.1733e-5 as printed
  here: real rays are then sharp at full aperture at all positions.
- The text of this patent prints d24 = 10.1500 and gives surface 25 the name r26. US6646814B2 prints
  0.1500 and r25.
- The table was read by an AI from the text of the patent and traced before it was taken.
