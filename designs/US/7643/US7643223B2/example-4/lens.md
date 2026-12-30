# Folded zoom lens for flat cameras, 5.07 to 19.5 mm, example 4

- lens: US7643223B2/example-4
- source: US7643223B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 19.5
- f_number: 3.57 to 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for flat digital cameras, from the patent "Image pickup apparatus having
optical path reflecting zoom lens system". A prism behind the first lens turns the light by 90
degrees, so the lens lies inside the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: see the table.
- Field: image heights up to 3.84.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field | d6 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 40.85 | 0.6 | 7.66 | 10.45 | 2.9 |
| 2 | 9.36 | 4.37 | 22.16 | 4.29 | 3.98 | 6.34 | 6.99 |
| 3 | 19.5 | 5.1 | 10.95 | 7.78 | 0.5 | 1.05 | 12.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 2.00069 / 25.46 |  |
| 2 | 11.678 | 2.17 | air |  |
| 3 | infinity | 8.4 | 1.90366 / 31.32 | prism that turns the light by 90 degrees, unfolded |
| 4 | infinity | 0.16 | air |  |
| 5 | 16.037 | 2.64 | 1.76802 / 49.24 | asphere |
| 6 | -15.692 | d6 | air | asphere |
| 7 | -57.513 | 0.7 | 1.88300 / 40.76 |  |
| 8 | 11.157 | 1.05 | air |  |
| 9 | -21.049 | 1.62 | 1.92286 / 20.88 |  |
| 10 | -6.983 | 0.7 | 1.88300 / 40.76 |  |
| 11 | 237.248 | d11 | air |  |
| 12 | 6.832 | 1.23 | 1.55087 / 71.79 | asphere |
| 13 | 18.866 | 0.63 | air | asphere |
| 14 | infinity | d14 | air | aperture stop |
| 15 | 8.327 | 2.44 | 1.55087 / 71.79 | asphere |
| 16 | -28.146 | 0.15 | air | asphere |
| 17 | 8.647 | 2.66 | 1.88300 / 40.76 |  |
| 18 | -39.717 | 0.74 | 2.00069 / 25.46 |  |
| 19 | 4.56 | d19 | air |  |
| 20 | 10.171 | 2.94 | 1.49700 / 81.54 | asphere |
| 21 | -121.543 | 2.49 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.7072E-06 | -4.77883E-06 | 2.63447E-07 | -5.49536E-09 |
| 6 | 0 | 9.65912E-05 | -2.86497E-06 | 1.77246E-07 | -4.17301E-09 |
| 12 | 0 | 1.3632E-03 | 4.54543E-06 | 9.34431E-06 | 0 |
| 13 | 0 | 2.03644E-03 | -5.56638E-06 | 1.59247E-05 | 0 |
| 15 | 0 | -2.88102E-04 | -3.59977E-05 | 2.96404E-06 | -1.34151E-07 |
| 16 | 0 | -7.82012E-05 | -3.28073E-05 | 2.55029E-06 | -1.13782E-07 |
| 20 | 0 | -4.0715E-05 | 3.37619E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.02 | printed | zoom data of Example 4 |
| f_2 | focal length | position 2 | 9.36 | mm | 0.02 | printed | zoom data of Example 4 |
| f_3 | focal length | position 3 | 19.5 | mm | 0.02 | printed | zoom data of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism is unfolded here: the light goes straight on through a block of glass.
- Traced in space with 80 % of the aperture, a point at nine tenths of the field is blurred over
  1.3, 4.6 and 2.0 micrometers rms at the three settings, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
