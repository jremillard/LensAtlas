# Folded zoom lens for flat cameras, 5.08 to 17.75 mm, example 1

- lens: US7643223B2/example-1
- source: US7643223B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 17.75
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

| position | focal length | F-number | half field | d6 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.08 | 3.57 | 41.44 | 0.6 | 7.56 | 8.91 | 2.78 | 3.16 |
| 2 | 9.24 | 4.51 | 22.34 | 4.07 | 4.1 | 5.11 | 6.97 | 2.76 |
| 3 | 17.75 | 5.1 | 11.92 | 7.66 | 0.5 | 1.05 | 9.7 | 4.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.879 | 0.74 | 2.00069 / 25.46 |  |
| 2 | 9.501 | 2.64 | air |  |
| 3 | infinity | 8.2 | 1.90366 / 31.31 | prism that turns the light by 90 degrees, unfolded |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.185 | 2.8 | 1.76802 / 49.24 | asphere |
| 6 | -14.366 | d6 | air | asphere |
| 7 | -25.592 | 0.74 | 1.83481 / 42.71 | asphere |
| 8 | 26.661 | 0.74 | air | asphere |
| 9 | -17.188 | 1.81 | 1.92286 / 20.88 |  |
| 10 | -7.239 | 0.7 | 1.88300 / 40.76 |  |
| 11 | 66.345 | d11 | air |  |
| 12 | 19.931 | 1.01 | 1.67790 / 55.34 | asphere |
| 13 | -61.239 | 0.6 | air | asphere |
| 14 | infinity | d14 | air | aperture stop |
| 15 | 7.455 | 2.52 | 1.49700 / 81.54 | asphere |
| 16 | -24.398 | 0.15 | air | asphere |
| 17 | 7.284 | 3 | 1.75500 / 52.32 |  |
| 18 | -26.33 | 0.61 | 2.00330 / 28.27 |  |
| 19 | 4.475 | d19 | air |  |
| 20 | 12.017 | 2.18 | 1.49700 / 81.54 |  |
| 21 | -60.611 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.35814E-05 | -2.66941E-06 | 1.24427E-07 | -2.70997E-09 |
| 6 | 0 | 4.27276E-05 | -1.53073E-06 | 7.81923E-08 | -1.96173E-09 |
| 7 | 0 | 3.46457E-04 | -3.10453E-05 | 9.28879E-07 | -1.68327E-08 |
| 8 | 0 | 3.37536E-04 | -2.54529E-05 | 2.09249E-07 | 0 |
| 12 | 0 | 2.41522E-04 | 2.10041E-05 | -9.98821E-07 | 0 |
| 13 | 0 | 1.88466E-04 | 4.20577E-05 | -2.44231E-06 | 0 |
| 15 | 0 | -2.22549E-04 | 4.16143E-05 | -2.788E-06 | 1.22405E-07 |
| 16 | 0 | 1.41387E-04 | 3.82748E-05 | -2.26325E-06 | 1.26788E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.02 | printed | zoom data of Example 1 |
| f_2 | focal length | position 2 | 9.24 | mm | 0.02 | printed | zoom data of Example 1 |
| f_3 | focal length | position 3 | 17.75 | mm | 0.02 | printed | zoom data of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A8 of surface 5 is printed -1.24427e-07 and taken as +1.24427e-07, the sign it
  has in all other examples. With it a point near the edge of the picture is blurred over 0.002 to
  0.004 mm at all three settings; as printed it is spread over 0.07 to 0.23 mm.
- The prism is unfolded here: the light goes straight on through a block of glass.
- Traced in space with 80 % of the aperture, a point at nine tenths of the field is blurred over
  2.8, 4.1 and 2.0 micrometers rms at the three settings, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
