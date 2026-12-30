# Folded zoom lens for flat cameras, 5.08 to 17.73 mm, example 3

- lens: US7643223B2/example-3
- source: US7643223B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.08 to 17.73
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
| 1 | 5.08 | 3.57 | 40.86 | 0.6 | 7.94 | 8.95 | 2.84 | 2.56 |
| 2 | 9.32 | 4.48 | 22.07 | 4.28 | 4.29 | 4.86 | 7.5 | 1.96 |
| 3 | 17.73 | 5.1 | 11.94 | 8.06 | 0.5 | 1.05 | 10.49 | 2.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.793 | 0.8 | 2.00069 / 25.46 |  |
| 2 | 10.296 | 2.35 | air |  |
| 3 | infinity | 8.4 | 1.90366 / 31.31 | prism that turns the light by 90 degrees, unfolded |
| 4 | infinity | 0.16 | air |  |
| 5 | 19.319 | 2.8 | 1.76802 / 49.24 | asphere |
| 6 | -14.066 | d6 | air | asphere |
| 7 | -63.073 | 0.71 | 1.88300 / 40.76 | asphere |
| 8 | 16.117 | 0.96 | air |  |
| 9 | -13.958 | 1.62 | 1.92286 / 20.88 |  |
| 10 | -6.291 | 0.7 | 1.88300 / 40.76 |  |
| 11 | -1134.962 | d11 | air |  |
| 12 | 7.264 | 1.14 | 1.55087 / 71.79 | asphere |
| 13 | 23.042 | 0.63 | air | asphere |
| 14 | infinity | d14 | air | aperture stop |
| 15 | 7.912 | 2.38 | 1.55087 / 71.79 | asphere |
| 16 | 46.701 | 0.15 | air | asphere |
| 17 | 7.3 | 2.96 | 1.88300 / 40.76 |  |
| 18 | -11.443 | 0.66 | 2.00069 / 25.46 |  |
| 19 | 4.915 | d19 | air |  |
| 20 | 9.243 | 2.35 | 1.49700 / 81.54 |  |
| 21 | 266.816 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.96935E-07 | -5.02527E-06 | 2.31046E-07 | -4.67786E-09 |
| 6 | 0 | 8.56548E-05 | -3.14941E-06 | 1.50538E-07 | -3.40658E-09 |
| 7 | 0 | -3.56844E-06 | 9.98511E-07 | -1.60774E-07 | 0 |
| 12 | 0 | 1.59568E-03 | 4.25525E-05 | 1.09265E-05 | 0 |
| 13 | 0 | 2.14185E-03 | 6.47142E-05 | 1.62205E-05 | 0 |
| 15 | 0 | 7.15811E-04 | 2.38332E-05 | 8.38892E-07 | 4.82105E-08 |
| 16 | 0 | 1.2287E-03 | 3.94324E-05 | -2.46195E-07 | 2.99993E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.08 | mm | 0.02 | printed | zoom data of Example 3 |
| f_2 | focal length | position 2 | 9.32 | mm | 0.02 | printed | zoom data of Example 3 |
| f_3 | focal length | position 3 | 17.73 | mm | 0.02 | printed | zoom data of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism is unfolded here: the light goes straight on through a block of glass.
- Traced in space with 80 % of the aperture, a point at nine tenths of the field is blurred over
  3.2, 4.5 and 3.8 micrometers rms at the three settings, so all aspheric terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
