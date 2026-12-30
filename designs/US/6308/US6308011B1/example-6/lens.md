# Zoom lens, 8 elements, 1 to 2.9 mm, f/2.4 to 4.4

- lens: US6308011B1/example-6
- source: US6308011B1
- example: Numerical example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.9
- f_number: 2.4 to 4.4
- half_field_deg: 30.5 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 8 elements with 2 aspheric surfaces. The focal length is 1 to 2.9 mm at f/2.4 to
4.4, with a half field of 30.5 to 11.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 30.5 | 3.23 | 0.64 | 0.7546711 |
| 2 | 2.25 | not given | not given | 0.75 | 2.21 | 0.7415137 |
| 3 | 2.9 | 4.4 | 11.2 | 0.31 | 3 | 0.7438277 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0939 | 0.3258 | 1.6935 / 53.2 |  |
| 2 | 1.8792 | 0.2006 | air | asphere |
| 3 | 8.7679 | 0.1417 | 1.68923 / 45.8 |  |
| 4 | 1.2272 | 0.4576 | air |  |
| 5 | 1.887 | 0.3258 | 1.84666 / 23.8 |  |
| 6 | 4.0681 | d6 | air |  |
| 7 | infinity | 0.2125 | air | stop |
| 8 | 2.3279 | 0.2267 | 1.6935 / 53.2 | asphere |
| 9 | 8.7349 | 0.0966 | air |  |
| 10 | 1.4154 | 0.2833 | 1.71 / 53.6 |  |
| 11 | -17.5041 | 0.0483 | air |  |
| 12 | 8.0964 | 0.3906 | 1.80518 / 25.4 |  |
| 13 | 0.9504 | 0.2833 | air |  |
| 14 | 5.6747 | 0.2267 | 1.60311 / 60.6 |  |
| 15 | -3.4386 | d15 | air |  |
| 16 | 6.9568 | 0.2408 | 1.60311 / 60.6 |  |
| 17 | -5.4791 | 0.1097 | air |  |
| 18 | infinity | 0.4845 | 1.51633 / 64.2 | filter or cover glass |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.00542E-02 | -1.61322E-02 | -1.16121E-04 | -9.13813E-04 |
| 8 | -2.07944 | -1.0624E-02 | -1.0481E-02 | -3.13028E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 6 in text.md |
| f_2 | focal length | position 2 | 2.25 | mm | 0.009 | printed | lens table of numerical example 6 in text.md |
| f_3 | focal length | position 3 | 2.9 | mm | 0.0116 | printed | lens table of numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The list of aspheric terms is printed under the letters K, B, C, D, E and F, but the first number
  is the radius of the surface again. So the numbers belong to R, K, B, C, D and E (radius, K, A4,
  A6, A8 and A10). Read this way the light on the axis comes together at both ends of the zoom
  range; read as printed no light gets through.
- The table was read by an AI from the text of the patent and traced before it was taken.
