# Folded zoom lens for flat cameras, 5.07 to 17.4 mm, example 5

- lens: US7643223B2/example-5
- source: US7643223B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.4
- f_number: 3.57 to 4.55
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

| position | focal length | F-number | half field | d6 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 39.12 | 0.6 | 10.6 | 6.08 | 1.51 |
| 2 | 9.4 | 4.05 | 22.03 | 6.62 | 4.58 | 4.22 | 3.37 |
| 3 | 17.4 | 4.55 | 12.17 | 10.7 | 0.5 | 2.05 | 5.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -215.357 | 0.8 | 2.00170 / 20.60 |  |
| 2 | 11.627 | 1.81 | air | asphere |
| 3 | infinity | 8.4 | 1.81600 / 46.62 | prism that turns the light by 90 degrees, unfolded |
| 4 | infinity | 0.3 | air |  |
| 5 | 9.196 | 2.58 | 1.80139 / 45.45 | asphere |
| 6 | 2066.991 | d6 | air | asphere |
| 7 | -101.388 | 0.5 | 1.88300 / 40.76 |  |
| 8 | 10.175 | 1.11 | air |  |
| 9 | -102.211 | 1.3 | 1.92286 / 20.88 |  |
| 10 | -7.495 | 0.46 | 1.88300 / 40.76 |  |
| 11 | 19.286 | d11 | air |  |
| 12 | 7.438 | 1.55 | 1.67790 / 55.34 | asphere |
| 13 | 48.124 | 1 | air | asphere |
| 14 | infinity | d14 | air | aperture stop |
| 15 | 8.066 | 3.27 | 1.62299 / 58.12 | asphere |
| 16 | -6.213 | 0.54 | 1.92286 / 20.88 |  |
| 17 | -12.576 | d17 | air |  |
| 18 | -12.055 | 0.5 | 2.00330 / 28.27 |  |
| 19 | 6.159 | 3.27 | 1.51633 / 64.14 |  |
| 20 | -12.008 | 0.96 | air |  |
| 21 | 11.752 | 1.8 | 1.84666 / 23.78 |  |
| 22 | 13.545 | 2.44 | air |  |
| 23 | infinity | 0.5 | 1.51680 / 64.20 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51680 / 64.20 |  |
| 26 | infinity | 0.37 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.80087E-04 | 2.57808E-07 | -6.141E-09 | 0 |
| 5 | 0 | -9.94851E-05 | -1.07743E-06 | 6.82436E-09 | -7.48279E-12 |
| 6 | 0 | 1.76563E-04 | -1.61036E-06 | 2.96282E-08 | -5.43384E-11 |
| 12 | 0 | 1.9078E-04 | 1.24591E-05 | 1.38666E-06 | 3.36379E-08 |
| 13 | 0 | 5.39898E-04 | 7.51223E-06 | 3.65925E-06 | -5.29379E-08 |
| 15 | 0 | -4.16938E-04 | 3.24274E-05 | -4.85028E-06 | 2.36668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.02 | printed | zoom data of Example 5 |
| f_2 | focal length | position 2 | 9.4 | mm | 0.02 | printed | zoom data of Example 5 |
| f_3 | focal length | position 3 | 17.4 | mm | 0.02 | printed | zoom data of Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism is unfolded here: the light goes straight on through a block of glass.
- Traced in space with 80 % of the aperture, a point at nine tenths of the field is blurred over
  3.0, 4.3 and 5.4 micrometers rms at the three settings, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
