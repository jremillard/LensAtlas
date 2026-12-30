# Viewfinder eyepiece, 5 elements, 20.34 mm

- lens: US12535651B2/example-5
- source: US12535651B2
- example: Numerical Example 5, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.34
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and eight aspheric surfaces. The focal
length is 20.34 mm. The table gives 3 positions.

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
| 1 | 20.34 | 4.4482 |
| 2 |  | 2.9733 |
| 3 |  | 5.7964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -90.5205 | 6.5 | 1.6355 / 23.89 | element 1, asphere |
| 4 | -41.3163 | 0.3 | air | asphere |
| 5 | 75 | 6.8 | 1.76802 / 49.24 | element 2 |
| 6 | -13.5 | 3.5606 | air | asphere |
| 7 | -6.4067 | 2.3288 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -33.1333 | 0.278 | air | asphere |
| 9 | -340.5535 | 6.4372 | 1.535 / 55.73 | element 4 |
| 10 | -16.2542 | 0.3 | air | asphere |
| 11 | 77.76006 | 2.7958 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -63.96055 | 25 | air | asphere |
| 13 | infinity | -998.3271 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.1694E-04 | -8.4534E-06 | 1.0352E-07 | -3.6027E-10 |
| 4 | -61.381 | 1.0833E-04 | -2.9569E-06 | 2.0507E-08 | -4.4958E-11 |
| 6 | -2.9563 | -1.5395E-04 | 2.0519E-06 | -1.199E-08 | 2.8576E-11 |
| 7 | -0.79007 | 6.7172E-04 | -4.2179E-06 | 1.8033E-08 | -2.9936E-11 |
| 8 | 0 | 2.2129E-04 | -1.6369E-06 | 5.6457E-09 | -8.2407E-12 |
| 10 | -4.571 | -7.1967E-05 | 2.3846E-07 | -6.0412E-10 | -3.4289E-13 |
| 11 | 0 | -1.9276E-04 | 6.5844E-07 | 6.0617E-10 | -4.9016E-12 |
| 12 | 17.727 | -1.2376E-04 | 3.6135E-07 | 6.8111E-10 | -1.252E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.34 | mm | 0.02 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.3 degrees.
- The text prints K of surface 12 as "17727E+01". It is read as 1.7727E+01; with it the edge of the
  field lands on the display at a height of 8.20, half of the printed diagonal of 16.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
