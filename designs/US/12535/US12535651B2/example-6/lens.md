# Viewfinder eyepiece, 5 elements, 20.27 mm

- lens: US12535651B2/example-6
- source: US12535651B2
- example: Numerical Example 6, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.27
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.27 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 8.2.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 |
|---|---|---|
| 1 | 20.27 | 5.1389 |
| 2 |  | 3.6462 |
| 3 |  | 6.4725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -288.4086 | 6.5 | 1.535 / 55.73 | element 1, asphere |
| 4 | -32.1501 | 0.3 | air | asphere |
| 5 | 75 | 6.4 | 1.85135 / 40.1 | element 2 |
| 6 | -16.1319 | 4.3983 | air | asphere |
| 7 | -6.5562 | 2.1222 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -118.4118 | 0.3 | air | asphere |
| 9 | 65.0122 | 6.3127 | 1.535 / 55.73 | element 4, asphere |
| 10 | -13.4575 | 0.3 | air | asphere |
| 11 | 183.8765 | 2.889 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -66.43199 | 25 | air | asphere |
| 13 | infinity | -998.8486 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.0628E-04 | -3.3527E-06 | 5.8791E-08 | -2.0316E-10 |
| 4 | 0 | -1.7798E-04 | 3.2885E-07 | 1.9473E-09 | 0 |
| 6 | -6.3872 | -7.4474E-05 | 6.4186E-07 | -3.4837E-09 | 8.3797E-12 |
| 7 | -0.86009 | 4.9614E-04 | -2.238E-06 | 5.8494E-09 | -5.6872E-12 |
| 8 | 0 | 8.104E-05 | -7.3421E-07 | 3.4614E-09 | -8.7024E-12 |
| 9 | 0 | -3.517E-05 | -1.6385E-07 | 1.1017E-09 | 0 |
| 10 | -1.7667 | 9.3777E-05 | -2.0412E-07 | -3.137E-09 | 1.3891E-11 |
| 11 | 0 | -1.1844E-04 | 5.0914E-07 | -4.2791E-10 | 0 |
| 12 | 6.8843 | -1.2877E-04 | 6.6126E-07 | -1.3047E-09 | 2.4276E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.27 | mm | 0.02 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.2 degrees.
- The text prints "-6.3872+00" without the letter E; it is read as -6.3872E+00.
- The table was read by an AI from the text of the patent and traced before it was taken.
