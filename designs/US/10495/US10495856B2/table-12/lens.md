# Wide-angle lens with low distortion, 6 elements, 3.736 mm

- lens: US10495856B2/table-12
- source: US10495856B2
- example: Example 8, table 12 in text.md (aspheres in table 13)
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.736
- f_number: 2.0
- half_field_deg: 47.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens in four groups for small digital cameras. The patent keeps color errors and
distortion small.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.215 | 1.03 | 1.618 / 63.417 |  |
| 2 | 6.259 | 1.402 | air |  |
| 3 | 22.188 | 2.575 | 1.535 / 56.197 | asphere |
| 4 | 5.294 | 5.191 | air | asphere |
| 5 | 37.775 | 4.191 | 1.788 / 47.508 |  |
| 6 | -11.424 | 5.988 | air |  |
| 7 | infinity | 0.558 | air | stop |
| 8 | 11.016 | 3.111 | 1.618 / 63.417 |  |
| 9 | -5.367 | 0.515 | 1.847 / 23.791 |  |
| 10 | -19.247 | 0.129 | air |  |
| 11 | infinity | 2.575 | 1.535 / 56.197 | asphere |
| 12 | -9.267 | 0.515 | air | asphere |
| 13 | infinity | 0.515 | 1.517 / 64.212 | cover glass |
| 14 | infinity | 4.767 | air |  |
| 15 | infinity | 0.515 | 1.516 / 64.115 | cover glass |
| 16 | infinity | 0.515 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.4835789E-03 | -6.1817855E-05 | 1.3416774E-06 | -1.8247677E-08 |
| 4 | 0 | 2.8302769E-03 | -4.0818648E-05 | -3.6491814E-06 | 0 |
| 11 | 0 | 6.9811457E-04 | 1.3804927E-04 | -4.9894005E-06 | 0 |
| 12 | 0 | 2.1559238E-03 | 1.9344201E-05 | 1.0534932E-05 | -5.003017E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.736 | mm | 0.0149 | printed | table 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
