# Projection zoom lens, 14 elements, 13 to 19.6 mm, f/2.58 to 3.24

- lens: US9664883B2/example-7
- source: US9664883B2
- example: Example 7, in text.md
- type: projection zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 13 to 19.6
- f_number: 2.58 to 3.24
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Image display device". It has 14 elements with 3
aspheric surfaces. The focal length is 13 to 19.6 mm at f/2.58 to 3.24, with a half field of 42.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 20.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d13 | d15 | d20 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 2.58 | 42.1 | 1600 | 10.27 | 9 | 7.92 | 1.53 | 32.088 |
| 2 | not given | not given | not given | 1600 | 11.96 | 3.68 | 4.57 | 3.06 | 37.51 |
| 3 | 19.6 | 3.24 | not given | 1600 | 11.49 | 0.8 | 0.8 | 4.65 | 42.907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.492 | 2.3 | 1.90366 / 31.3 |  |
| 2 | 26.233 | 6.5 | air |  |
| 3 | -67.458 | 4 | 1.53159 / 55.7 | asphere |
| 4 | -187.393 | 3 | air | asphere |
| 5 | 54.685 | 2 | 1.92286 / 20.9 |  |
| 6 | 28.402 | d6 | air |  |
| 7 | 62.981 | 7.23 | 1.74077 / 27.8 |  |
| 8 | -48.178 | 0.3 | air |  |
| 9 | 500 | 1.5 | 1.497 / 81.5 |  |
| 10 | 16.74 | 7.19 | air |  |
| 11 | -49.641 | 5.59 | 1.64769 / 33.8 |  |
| 12 | -16.24 | 1.8 | 1.7725 / 49.6 |  |
| 13 | -672.705 | d13 | air |  |
| 14 | 72.632 | 4.94 | 1.72 / 46.0 |  |
| 15 | -62.077 | d15 | air |  |
| 16 | 25.305 | 3.22 | 1.6968 / 55.5 |  |
| 17 | 41.551 | 10.16 | air |  |
| 18 | 24.98 | 3.89 | 1.497 / 81.5 |  |
| 19 | -76.791 | 0.3 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -77.93 | 1.5 | 1.8061 / 33.3 |  |
| 22 | 12.959 | 4.72 | 1.48749 / 70.4 |  |
| 23 | -43.39 | 2.27 | air |  |
| 24 | -15.48 | 1.6 | 1.8061 / 40.9 |  |
| 25 | -23.073 | 0.3 | air |  |
| 26 | 90.115 | 4.45 | 1.51633 / 64.1 |  |
| 27 | -20.913 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.6234E-05 | -1.5415E-07 | 2.5366E-10 | -8.4776E-14 | -4.8871E-16 | 8.76E-19 | -7.4076E-22 |
| 4 | 0 | 7.4068E-05 | -8.5135E-08 | -1.0818E-10 | 7.2425E-13 | 4.4639E-16 | -7.1712E-18 | 8.5656E-21 |
| 27 | 0.393934714 | 1.5354E-05 | 3.8223E-08 | -3.4304E-10 | 1.0072E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.078 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.1176 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes backwards here, from the screen to the mirror chip, as in the table.
- The patent does not print Bf, the space in front of the cover glass of the chip. It is calculated
  for the screen at the printed distance of 1600 mm, so that the picture falls on the back of the
  cover glass; it includes the small gap between the glass and the chip, which is not printed. The
  first lens group stands still.
- The table was read by an AI from the text of the patent and traced before it was taken.
