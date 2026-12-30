# Viewfinder eyepiece, 5 elements, 20.3 mm

- lens: US12535651B2/example-4
- source: US12535651B2
- example: Numerical Example 4, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and seven aspheric surfaces. The focal
length is 20.3 mm. The table gives 3 positions.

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
| 1 | 20.3 | 3.6369 |
| 2 |  | 2.1534 |
| 3 |  | 4.978 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | 74.9429 | 6.513 | 1.6354 / 23.89 | element 1, asphere |
| 4 | 223.0104 | 0.3 | air |  |
| 5 | 70.7393 | 8.1345 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -13 | 3.9717 | air | asphere |
| 7 | -6.2804 | 1.9902 | 1.6354 / 23.89 | element 3, asphere |
| 8 | -23.6462 | 0.3 | air | asphere |
| 9 | -72.1372 | 4.9582 | 1.535 / 55.73 | element 4 |
| 10 | -12.0352 | 0.3 | air | asphere |
| 11 | -134.8437 | 3.6655 | 1.76802 / 49.24 | element 5 |
| 12 | -34.96431 | 25 | air | asphere |
| 13 | infinity | -999.0813 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.8483E-05 | -3.9554E-06 | 4.9532E-08 | -1.6446E-10 |
| 5 | 23.496 | 1.8479E-09 | 4.3767E-07 | -2.66E-09 | 0 |
| 6 | -4.5913 | -1.4711E-04 | 1.0952E-06 | -3.2748E-09 | -1.2089E-13 |
| 7 | -1.6738 | 1.2695E-04 | -9.6905E-07 | -2.5336E-09 | 2.0299E-11 |
| 8 | 0 | 1.8984E-04 | -1.0779E-06 | 2.2779E-09 | 0 |
| 10 | -1.0567 | 1.9533E-04 | -1.3936E-06 | 5.6856E-09 | -1.061E-11 |
| 12 | 4.0444 | -5.7651E-05 | 5.7166E-07 | -2.3253E-09 | 5.6732E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.02 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
