# Viewfinder eyepiece, 5 elements, 20.22 mm

- lens: US12535651B2/example-3
- source: US12535651B2
- example: Numerical Example 3, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.22
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and ten aspheric surfaces. The focal
length is 20.22 mm. The table gives 3 positions.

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
| 1 | 20.22 | 5.0169 |
| 2 |  | 3.5093 |
| 3 |  | 6.4134 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -48.7094 | 5.7247 | 1.535 / 55.73 | element 1, asphere |
| 4 | -12.3729 | 0.3 | air | asphere |
| 5 | 5374.598 | 6.2704 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -17.2292 | 3.1732 | air | asphere |
| 7 | -9.2756 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -205.9351 | 0.722 | air | asphere |
| 9 | -49.0318 | 6.5 | 1.535 / 55.73 | element 4, asphere |
| 10 | -15.1175 | 1.3152 | air | asphere |
| 11 | -799.9591 | 2.8339 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -37.77783 | 25 | air | asphere |
| 13 | infinity | -990.7222 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -6.753E-05 | -4.6021E-06 | 8.0643E-08 | -2.7014E-10 | -4.1239E-13 |
| 4 | 0 | 2.8677E-04 | -1.7441E-06 | 5.7379E-09 | 1.2367E-10 | -5.3087E-13 |
| 5 | -25938 | 9.353E-05 | -5.2231E-07 | 1.3382E-09 | -3.5973E-12 | 1.697E-15 |
| 6 | 0.41728 | -1.9386E-05 | 1.5114E-06 | -1.1541E-08 | 3.3833E-11 | 6.4912E-15 |
| 7 | -0.50747 | 1.9205E-04 | 3.3384E-07 | -8.1931E-09 | 4.2766E-11 | 0 |
| 8 | 0 | 3.4928E-05 | -2.7296E-07 | 6.0319E-10 | -1.0551E-12 | 3.9927E-15 |
| 9 | 0 | 2.1396E-04 | -2.0104E-06 | 6.4676E-09 | 9.7537E-12 | -7.4078E-14 |
| 10 | 0.020906 | 9.1438E-05 | -6.0388E-08 | -3.5521E-09 | 3.0786E-11 | -6.5713E-14 |
| 11 | 0 | -1.6129E-04 | 4.88E-07 | 2.5218E-09 | -1.7611E-11 | 1.8625E-14 |
| 12 | 0.23659 | -1.2211E-04 | 5.3032E-07 | -3.9557E-10 | -9.7629E-13 | -7.3908E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.22 | mm | 0.02 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.01, -4.36 and 2.49 dioptres
  in the three positions. The patent prints -1, -4.4 and 2.5.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.1 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
