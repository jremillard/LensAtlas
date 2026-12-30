# Zoom lens, 16 elements, 4.11 to 140.19 mm, f/3.13 to 5.9

- lens: US9304303B2/example-4
- source: US9304303B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 140.19
- f_number: 3.13 to 5.9
- half_field_deg: 44.25 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 16 elements and 6 aspheric surfaces. The focal length is 4.11 to 140.19
mm at f/3.13 to 5.9, with a half field of 44.25 to 1.64 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 3.13 | 44.25 | 0.869 | 38.312 | 6.284 | 4.711 | 2.481022 |
| 2 | 24 | 5.02 | 9.45 | 23.27 | 11.399 | 6.662 | 22.059 | 2.486012 |
| 3 | 140.19 | 5.9 | 1.635 | 43.459 | 1.884 | 15.561 | 26.272 | 2.414744 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.025 | 1.577 | 1.90366 / 31.32 | element 1 |
| 2 | 36.801 | 4.894 | 1.497 / 81.61 | element 2 |
| 3 | -341.569 | 0.1 | air |  |
| 4 | 35.448 | 4.005 | 1.62229 / 53.17 | element 3 |
| 5 | 215.951 | d5 | air |  |
| 6 | -582.835 | 0.603 | 1.91082 / 35.25 | element 4 |
| 7 | 8.727 | 5.135 | air |  |
| 8 | -17.747 | 0.749 | 1.883 / 40.8 | element 5 |
| 9 | 14.842 | 0.01 | 1.514 / 42.83 | element 6 |
| 10 | 14.842 | 2.672 | 2.00272 / 19.32 | element 7 |
| 11 | -55.848 | d11 | air | asphere |
| 12 | infinity | 1.15 | air | stop |
| 13 | 9.997 | 3.059 | 1.7433 / 49.33 | element 8, asphere |
| 14 | -24 | 0.01 | 1.514 / 42.83 | element 9 |
| 15 | -24 | 5.324 | 1.834 / 37.34 | element 10 |
| 16 | 6.777 | 0.01 | 1.514 / 42.83 | element 11 |
| 17 | 6.777 | 2.5 | 1.618 / 63.39 | element 12 |
| 18 | 61.357 | 0.943 | air |  |
| 19 | 72.486 | 1.2 | 1.53048 / 55.72 | element 13, asphere |
| 20 | -101.244 | d20 | air | asphere |
| 21 | 13.565 | 2.455 | 1.57098 / 50.8 | element 14 |
| 22 | -40.811 | 0.615 | 1.90366 / 31.32 | element 15 |
| 23 | 50.038 | d23 | air |  |
| 24 | 31.947 | 1.761 | 1.53048 / 55.72 | element 16, asphere |
| 25 | 50.711 | 0.618 | air | asphere |
| 26 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.9995476E-05 | 5.9300125E-08 | -4.12397E-09 | 5.6072596E-11 |
| 13 | 0.0192 | -4.5308335E-05 | 1.6998131E-07 | -1.0305262E-08 | 1.3671803E-10 |
| 19 | 0 | 2.2433487E-06 | -1.5924835E-05 | 4.8187007E-07 | -1.1986145E-08 |
| 20 | 0 | 2.0224326E-04 | -1.1886985E-05 | 3.943559E-07 | -7.3914496E-09 |
| 24 | 0 | -2.3059971E-03 | 1.5375941E-04 | -8.9078357E-06 | 1.8303116E-07 |
| 25 | 0 | -3.4012937E-03 | 2.299218E-04 | -1.1446638E-05 | 2.1662181E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.48 | mm | 0.00992 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.48 | mm | 0.012 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 140.19 | mm | 0.561 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.41 | mm | 0.0701 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
