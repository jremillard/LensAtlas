# Viewfinder eyepiece, 5 elements, 20.29 mm

- lens: US12535651B2/example-9
- source: US12535651B2
- example: Numerical Example 9, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.29
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.29 mm. The table gives 3 positions.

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
| 1 | 20.29 | 4.6487 |
| 2 |  | 3.1627 |
| 3 |  | 5.9877 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -653.254 | 6.5 | 1.535 / 55.73 | element 1, asphere |
| 4 | -36.1701 | 0.3 | air | asphere |
| 5 | 140.3264 | 6.4 | 1.85135 / 40.1 | element 2 |
| 6 | -13.9879 | 3.0999 | air | asphere |
| 7 | -9.1712 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | 260.3642 | 1.0109 | air | asphere |
| 9 | -89.0873 | 6.5 | 1.535 / 55.73 | element 4, asphere |
| 10 | -15.1344 | 0.3 | air | asphere |
| 11 | -1837.858 | 3.442 | 1.61686 / 60.41 | element 5, asphere |
| 12 | -35.20942 | 25 | air | asphere |
| 13 | infinity | -998.4127 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.2278E-04 | 3.1203E-06 | 6.3114E-09 | -7.2618E-11 |
| 4 | 0 | -1.1501E-04 | 6.887E-07 | 2.311E-09 | -8.6544E-12 |
| 6 | -1.4801 | 4.3907E-05 | -1.4295E-07 | -4.175E-10 | 2.0966E-12 |
| 7 | -0.84337 | 2.28E-04 | -1.2984E-06 | 3.9708E-09 | -1.243E-11 |
| 8 | 0 | -4.0809E-06 | -6.5819E-08 | -3.1372E-10 | 1.3115E-12 |
| 9 | 0 | 1.8629E-05 | 9.9521E-09 | 1.2974E-10 | -9.4334E-13 |
| 10 | -0.53804 | 3.4998E-05 | 6.2162E-08 | -5.6845E-11 | -1.1443E-12 |
| 11 | 0 | -8.1339E-05 | 4.4387E-08 | 1.0606E-09 | -2.7046E-12 |
| 12 | 2.5879 | -5.5568E-05 | 1.0208E-09 | 8.7943E-10 | -9.2046E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.29 | mm | 0.02 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
