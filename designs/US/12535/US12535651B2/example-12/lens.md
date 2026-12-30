# Viewfinder eyepiece, 6 elements, 20.12 mm

- lens: US12535651B2/example-12
- source: US12535651B2
- example: Numerical Example 12, in text.md
- type: viewfinder eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.12
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 6 elements and nine aspheric surfaces. The focal
length is 20.12 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 8.2.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 |
|---|---|---|
| 1 | 20.12 | 3.0437 |
| 2 |  | 1.5287 |
| 3 |  | 2.87899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | 20.967 | 6.5 | 1.535 / 55.73 | element 1, asphere |
| 4 | -56.58 | 1.1697 | air | asphere |
| 5 | 525.8788 | 6.4 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -18.1984 | 2.4446 | air | asphere |
| 7 | -12.3463 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -299.9893 | 0.6002 | air | asphere |
| 9 | -299.9953 | 4.9451 | 1.535 / 55.73 | element 4 |
| 10 | -24.905 | 0.3009 | air | asphere |
| 11 | -253.157 | 4.2832 | 1.535 / 55.73 | element 5 |
| 12 | -25.69055 | 1.8147 | air | asphere |
| 13 | -153.5472 | 2.217 | 1.535 / 55.73 | element 6 |
| 14 | -37.30241 | 25 | air | asphere |
| 15 | infinity | -940.52 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.3067E-04 | 5.099E-06 | -3.5447E-08 | 0 |
| 4 | 0 | -4.0322E-05 | 1.132E-07 | 6.1038E-10 | 1.0322E-11 |
| 5 | 1635.2 | -4.9445E-06 | -1.4399E-08 | 0 | 0 |
| 6 | 0.054765 | -9.279E-07 | -4.3356E-08 | 3.3474E-10 | 0 |
| 7 | -0.10337 | 1.5209E-05 | 2.5479E-07 | 3.3754E-10 | 4.7825E-12 |
| 8 | 0 | 2.6975E-07 | -9.7573E-09 | -5.6571E-12 | 4.4055E-14 |
| 10 | 0.47077 | -6.3805E-07 | 2.3012E-08 | -9.5137E-11 | 0 |
| 12 | -0.56266 | 5.5587E-06 | 1.7429E-10 | -9.5227E-11 | 0 |
| 14 | 0.85078 | 7.4053E-06 | 1.0805E-08 | 1.2935E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.12 | mm | 0.02 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.06, -4.34 and -1.45 dioptres
  in the three positions. The patent prints -1, -4.3 and -1.4.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 40.2 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
