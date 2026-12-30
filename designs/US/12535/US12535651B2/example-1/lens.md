# Viewfinder eyepiece, 5 elements, 20.37 mm

- lens: US12535651B2/example-1
- source: US12535651B2
- example: Numerical Example 1, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.37
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.37 mm. The table gives 3 positions.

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
| 1 | 20.37 | 5.0932 |
| 2 |  | 3.6283 |
| 3 |  | 6.4498 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -16.5374 | 4.5989 | 1.535 / 55.73 | element 1, asphere |
| 4 | -12.83 | 0.3 | air | asphere |
| 5 | 75 | 6.4 | 1.76802 / 49.24 | element 2 |
| 6 | -16.9577 | 3.1307 | air | asphere |
| 7 | -9.8844 | 2.2 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -238.6904 | 0.8304 | air | asphere |
| 9 | -36.0771 | 6.5 | 1.535 / 55.73 | element 4, asphere |
| 10 | -13.8581 | 0.3 | air | asphere |
| 11 | -5000 | 3.0189 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -40.70098 | 25 | air | asphere |
| 13 | infinity | -998.4526 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.6255E-04 | -3.9953E-06 | 8.0123E-08 | -4.648E-10 | 6.5285E-13 |
| 4 | 0 | 2.938E-04 | -2.1388E-06 | 2.0108E-08 | 8.8527E-11 | -7.3391E-13 |
| 6 | 0.41632 | -2.48E-05 | 1.4784E-06 | -1.2065E-08 | 3.9822E-11 | 0 |
| 7 | -0.42047 | 1.3033E-04 | 7.1699E-07 | -9.4556E-09 | 4.0473E-11 | 0 |
| 8 | 0 | 4.4826E-05 | -3.6299E-07 | -3.7443E-10 | 1.0412E-11 | -2.7155E-14 |
| 9 | 0 | 2.6291E-04 | -2.1049E-06 | 5.37E-09 | 1.5542E-11 | -8.1213E-14 |
| 10 | -0.13497 | 1.2223E-04 | -2.1517E-07 | -1.969E-09 | 1.9993E-11 | -3.8506E-14 |
| 11 | 0 | -1.1597E-04 | 1.388E-07 | 1.7953E-09 | -4.9552E-12 | -1.4248E-16 |
| 12 | 0.26238 | -1.1241E-04 | 4.3361E-07 | -1.0191E-09 | 3.4455E-12 | -3.5396E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.37 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.4 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
