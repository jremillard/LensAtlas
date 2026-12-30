# Folded zoom lens for flat cameras, 5.09 to 17.74 mm, example 2

- lens: US7643223B2/example-2
- source: US7643223B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.09 to 17.74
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
| 1 | 5.09 | 3.57 | 41.22 | 0.6 | 7.37 | 9.01 | 2.76 | 2.63 |
| 2 | 9.39 | 4.47 | 21.98 | 4.17 | 3.82 | 5.16 | 6.53 | 2.7 |
| 3 | 17.74 | 5.1 | 11.96 | 7.49 | 0.5 | 1.05 | 9.85 | 3.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.62 | 0.8 | 2.00069 / 25.46 |  |
| 2 | 10.091 | 2.42 | air |  |
| 3 | infinity | 8.2 | 1.90366 / 31.31 | prism that turns the light by 90 degrees, unfolded |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.799 | 2.8 | 1.76802 / 49.24 | asphere |
| 6 | -14.462 | d6 | air | asphere |
| 7 | -38.54 | 0.69 | 1.83481 / 42.71 | asphere |
| 8 | 22.125 | 1.02 | air | asphere |
| 9 | -12.291 | 1.81 | 1.92286 / 20.88 |  |
| 10 | -6.346 | 0.7 | 1.88300 / 40.76 |  |
| 11 | 388.644 | d11 | air |  |
| 12 | 12.627 | 1.07 | 1.67790 / 55.34 | asphere |
| 13 | 107.441 | 0.59 | air | asphere |
| 14 | infinity | d14 | air | aperture stop |
| 15 | 8.255 | 2.31 | 1.49700 / 81.54 | asphere |
| 16 | -26.827 | 0.15 | air | asphere |
| 17 | 6.965 | 3.36 | 1.75500 / 52.32 |  |
| 18 | -15.86 | 0.61 | 2.00330 / 28.27 |  |
| 19 | 4.442 | d19 | air |  |
| 20 | 10.799 | 2.53 | 1.48749 / 70.23 |  |
| 21 | -32.352 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.74286E-05 | -4.90551E-06 | 2.16049E-07 | -3.54125E-09 |
| 6 | 0 | 7.74875E-05 | -4.01517E-06 | 1.87904E-07 | -3.17544E-09 |
| 7 | 0 | 8.6983E-04 | -5.43495E-05 | 1.24045E-06 | -1.96967E-08 |
| 8 | 0 | 9.08E-04 | -4.45144E-05 | -2.03614E-08 | 0 |
| 12 | 0 | 8.02256E-04 | 3.87597E-05 | 8.67712E-07 | 0 |
| 13 | 0 | 9.09983E-04 | 4.81706E-05 | 1.20183E-06 | 0 |
| 15 | 0 | -3.82018E-06 | 3.54013E-05 | -2.64602E-06 | 1.47956E-07 |
| 16 | 0 | 2.12556E-04 | 3.84434E-05 | -3.21279E-06 | 2.00561E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.09 | mm | 0.02 | printed | zoom data of Example 2 |
| f_2 | focal length | position 2 | 9.39 | mm | 0.02 | printed | zoom data of Example 2 |
| f_3 | focal length | position 3 | 17.74 | mm | 0.02 | printed | zoom data of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism is unfolded here: the light goes straight on through a block of glass.
- Traced in space with 80 % of the aperture, a point at nine tenths of the field is blurred over
  1.6, 3.0 and 3.2 micrometers rms at the three settings, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
