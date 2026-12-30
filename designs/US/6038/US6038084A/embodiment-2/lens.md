# Zoom lens, 12 elements, 4.1 to 39 mm, f/1.5 to 4.5

- lens: US6038084A/embodiment-2
- source: US6038084A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 39
- f_number: 1.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements and 8
aspheric surfaces. The focal length is 4.1 to 39 mm at f/1.5 to 4.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d9 | d19 | d25 | d27 |
|---|---|---|---|---|---|---|
| 1 | 4.1 | 1.5 | 35.406 | 1.562 | 3.572 | 0.9983422 |
| 2 | 12.6 | 2 | 9.625 | 13.132 | 2.687 | 0.9888559 |
| 3 | 39 | 4.5 | 1 | 39.04 | 0.5 | 0.8980674 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.54 | 1 | 1.84705 / 25 | element 1, asphere |
| 2 | 17.149 | 0.1 | air |  |
| 3 | 17.157 | 0.6 | 1.68195 / 32.64 | element 2 |
| 4 | 9.732 | 6.776 | air |  |
| 5 | -115.208 | 0.6 | 1.48993 / 70.08 | element 3, asphere |
| 6 | 24.661 | 0.038 | air | asphere |
| 7 | 25.372 | 2.825 | 1.7985 / 22.6 | element 4 |
| 8 | -51.977 | 0.8 | 1.7545 / 51.57 | element 5 |
| 9 | 28.425 | d9 | air | asphere |
| 10 | infinity | 0 | air | stop |
| 11 | 14.951 | 1.948 | 1.7545 / 51.57 | element 6, asphere |
| 12 | -78.641 | 0.1 | air |  |
| 13 | 9.719 | 2.464 | 1.7545 / 51.57 | element 7 |
| 14 | 211.455 | 0.1 | air |  |
| 15 | 65.249 | 1.098 | 1.84198 / 25.12 | element 8 |
| 16 | 6.886 | 1.434 | air |  |
| 17 | 23.48 | 0.766 | 1.595 / 59.35 | element 9 |
| 18 | 59.599 | 0.297 | air | asphere |
| 19 | infinity | d19 | air |  |
| 20 | -8.196 | 0.6 | 1.60239 / 34.59 | element 10, asphere |
| 21 | 14.305 | 0.1 | air |  |
| 22 | 12.891 | 0.676 | 1.7985 / 22.6 | element 11 |
| 23 | 16.509 | 0.103 | air |  |
| 24 | 16.873 | 2.834 | 1.7545 / 51.57 | element 12 |
| 25 | -6.618 | d25 | air | asphere |
| 26 | infinity | 3.4 | 1.5168 / 64.2 | filter |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.9384E-05 | 5.2957E-07 | -3.2631E-09 | 1.4465E-11 | -2.5998E-14 |
| 5 | 0 | -1.7338E-05 | -1.3443E-07 | -6.093E-09 | 2.634E-10 | -1.7886E-12 |
| 6 | 0 | -1.679E-04 | 1.3513E-06 | 7.6036E-09 | 0 | 0 |
| 9 | 0 | 7.9814E-07 | -6.4134E-07 | -4.0076E-09 | 3.5E-11 | -4.9658E-13 |
| 11 | 0 | -6.0852E-05 | -2.6264E-07 | 2.1554E-09 | 3.9938E-11 | -1.3491E-12 |
| 18 | 0 | 2.7451E-05 | 3.9292E-07 | -1.5431E-09 | 2.231E-10 | 1.4701E-11 |
| 20 | 0 | -5.2593E-04 | -3.0643E-05 | 3.2031E-06 | -8.8175E-08 | 1.7534E-09 |
| 25 | 0 | 5.665E-04 | -5.4957E-07 | 4.284E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.0164 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.6 | mm | 0.0504 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 39 | mm | 0.18 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: A12 of surface 18 (printed -0.14701 x 10^-10) and A8 of surface 25 (printed
  -0.42840 x 10^-6) are taken with a plus sign. Real rays at full aperture then stay within 0.02 mm
  on the axis at all three positions; as printed they miss by up to 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
