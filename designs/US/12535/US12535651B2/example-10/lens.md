# Viewfinder eyepiece, 5 elements, 20.31 mm

- lens: US12535651B2/example-10
- source: US12535651B2
- example: Numerical Example 10, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.31
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.31 mm. The table gives 3 positions.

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
| 1 | 20.31 | 4.6706 |
| 2 |  | 3.19 |
| 3 |  | 6.014 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | 1442.812 | 6.5 | 1.58946 / 32.36 | element 1, asphere |
| 4 | -50.973 | 0.3 | air | asphere |
| 5 | 133.6694 | 6.6031 | 1.84137 / 41.01 | element 2 |
| 6 | -13.5 | 3.1004 | air | asphere |
| 7 | -7.8216 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -673.1108 | 0.6004 | air | asphere |
| 9 | -730.3613 | 6.4774 | 1.535 / 55.73 | element 4, asphere |
| 10 | -14.2868 | 0.3 | air | asphere |
| 11 | -5000.211 | 3.3939 | 1.682 / 55.13 | element 5, asphere |
| 12 | -40.4794 | 25 | air | asphere |
| 13 | infinity | -998.5053 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.7519E-04 | -2.0088E-06 | 5.8394E-08 | -2.4208E-10 |
| 4 | 0 | -1.0802E-04 | 9.0057E-08 | 5.937E-09 | -1.4576E-11 |
| 6 | -2.2201 | 4.1531E-07 | 1.3965E-07 | -2.5057E-09 | 9.2726E-12 |
| 7 | -0.75175 | 3.6762E-04 | -2.1204E-06 | 9.2022E-09 | -1.5977E-11 |
| 8 | 0 | 3.6817E-06 | -1.4105E-07 | 1.0005E-09 | -2.9912E-12 |
| 9 | 0 | -1.6741E-06 | -2.4996E-08 | 1.5535E-10 | 0 |
| 10 | -1.8915 | 6.6361E-05 | -5.4653E-07 | 1.2599E-09 | -3.8434E-13 |
| 11 | 0 | -8.3653E-05 | 2.1545E-07 | 1.7854E-10 | -7.5124E-13 |
| 12 | 0.64247 | -9.778E-05 | 5.0708E-07 | -1.5087E-09 | 2.7296E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.31 | mm | 0.02 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.3 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
