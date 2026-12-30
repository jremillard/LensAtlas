# Zoom lens, 11 elements, 36.2 to 77.246 mm, f/2.88 to 5.71

- lens: US5956185A/example-3
- source: US5956185A
- example: Third example, TABLE 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.2 to 77.246
- f_number: 2.88 to 5.71
- half_field_deg: 31.13 to 15.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 11 elements and 1 aspheric surface. The focal length is 36.2 to 77.246 mm at f/2.88 to 5.71,
with a half field of 31.13 to 15.51 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.88 | 31.13 | 4.3397 | 12.0965 | 5.998 |
| 2 | 77.246 | 5.71 | 15.51 | 11.6867 | 1 | 44.472 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.379 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | -32.461 | 0.1 | air |  |
| 3 | -202.664 | 2.78 | 1.56907 / 71.3 | element 2 |
| 4 | -24.58 | d4 | air |  |
| 5 | -28.782 | 0.8 | 1.61272 / 58.58 | element 3 |
| 6 | 10.106 | 4.82 | 1.81474 / 37.03 | element 4 |
| 7 | 159.131 | 0.97 | air | asphere |
| 8 | -42.734 | 3.24 | 1.8061 / 33.27 | element 5 |
| 9 | -158.911 | 0.15 | air |  |
| 10 | 175.836 | 3.69 | 1.56384 / 60.83 | element 6 |
| 11 | -25.101 | 1.31 | air |  |
| 12 | infinity | 5.12 | 1.56907 / 71.3 | element 7 |
| 13 | -11.857 | 1 | 1.84666 / 23.78 | element 8 |
| 14 | -19.101 | d14 | air |  |
| 15 | -124.396 | 2.31 | 1.84666 / 23.78 | element 9 |
| 16 | -36.704 | 0.12 | air |  |
| 17 | -83.295 | 1.2 | 1.77225 / 49.62 | element 10 |
| 18 | 43.278 | 8.72 | air |  |
| 19 | -17.456 | 1.2 | 1.64 / 60.2 | element 11 |
| 20 | -46.384 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 47.44974864 | 5.733419E-05 | 1.39805571E-07 | 1.115031642E-09 | 7.610090765E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Third example, TABLE 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.998 | mm | 0.2172 | printed | Third example, TABLE 5 in text.md |
| f_2 | focal length | position 2 | 77.246 | mm | 0.309 | printed | Third example, TABLE 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.472 | mm | 0.463476 | printed | Third example, TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the first and the second lens group and lets it move with the
  second one, but the table does not have it. The first surface of the second group is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
