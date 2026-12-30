# Zoom lens, 9 elements, 1 to 2.89 mm, f/2.4 to 4.3

- lens: US6308011B1/example-8
- source: US6308011B1
- example: Numerical example 8, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.89
- f_number: 2.4 to 4.3
- half_field_deg: 30.6 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 9 elements with 2 aspheric surfaces. The focal length is 1 to 2.89 mm at f/2.4 to
4.3, with a half field of 30.6 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/5
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 30.6 | 3.23 | 0.74 | 0.7277221 |
| 2 | 2.25 | not given | not given | 0.74 | 2.3 | 0.7259873 |
| 3 | 2.89 | 4.3 | 11.2 | 0.3 | 3.1 | 0.722813 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.938 | 0.3254 | 1.6935 / 53.2 |  |
| 2 | 1.814 | 0.1472 | air | asphere |
| 3 | 4.6905 | 0.1415 | 1.77 / 42.4 |  |
| 4 | 1.2569 | 0.444 | air |  |
| 5 | 1.9246 | 0.3254 | 1.84666 / 23.8 |  |
| 6 | 4.4613 | d6 | air |  |
| 7 | infinity | 0.2122 | air | stop |
| 8 | 2.3116 | 0.2264 | 1.6935 / 53.2 | asphere |
| 9 | 5.6698 | 0.0965 | air |  |
| 10 | 1.4815 | 0.283 | 1.8 / 40.6 |  |
| 11 | 61.7896 | 0.0483 | air |  |
| 12 | 7.5386 | 0.283 | 1.83 / 41.7 |  |
| 13 | -4.5462 | 0.14 | 1.80518 / 25.4 |  |
| 14 | 0.9699 | 0.283 | air |  |
| 15 | 3.9362 | 0.2264 | 1.60311 / 60.6 |  |
| 16 | -3.6506 | d16 | air |  |
| 17 | 5.5818 | 0.2405 | 1.60311 / 60.6 |  |
| 18 | -7.2676 | 0.1095 | air |  |
| 19 | infinity | 0.4839 | 1.51633 / 64.2 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.43194E-02 | -2.03616E-02 | 4.93345E-03 | -3.15447E-03 |
| 8 | -0.767909 | -1.84587E-02 | -5.91127E-03 | -5.40833E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 8 in text.md |
| f_2 | focal length | position 2 | 2.25 | mm | 0.009 | printed | lens table of numerical example 8 in text.md |
| f_3 | focal length | position 3 | 2.89 | mm | 0.0116 | printed | lens table of numerical example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspheric terms is printed under the letters K, B, C, D, E and F, but the first number
  is the radius of the surface again. So the numbers belong to R, K, B, C, D and E (radius, K, A4,
  A6, A8 and A10). Read this way the light on the axis comes together at both ends of the zoom
  range; read as printed no light gets through.
- The table was read by an AI from the text of the patent and traced before it was taken.
