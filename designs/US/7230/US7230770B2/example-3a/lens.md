# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-3a
- source: US7230770B2
- example: Table 3A in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.92766
- f_number: 2.39
- half_field_deg: 47.1
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens for rear projection television with a flat display panel, telecentric on the
display side, with a long space inside for a folding mirror. By 3M Innovative Properties Company,
from the patent "Projection lenses having color-correcting rear lens units".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 718.391 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.6475 | 5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 17.4828 | 25.58 | air | asphere |
| 3 | -1053.437 | 6 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 27.742 | 35.79 | air | asphere |
| 5 | 186.96 | 16.04 | 1.701533 / 41.2 | element 3 |
| 6 | -34.217 | 3.1 | 1.717357 / 29.5 | cemented, element 4 |
| 7 | -60.335 | 31.48 | air |  |
| 8 | infinity | 24 | air |  |
| 9 | infinity | 5.84 | air | stop |
| 10 | -133.9 | 3 | 1.516328 / 64.1 | element 5 |
| 11 | -77.68 | 15.92 | air |  |
| 12 | -220.075 | 7.6 | 1.455998 / 90.3 | element 6 |
| 13 | -17.828 | 1.56 | 1.803996 / 46.6 | cemented, element 7 |
| 14 | -43.893 | 2.44 | air |  |
| 15 | 47.77 | 7.7 | 1.602999 / 65.4 | element 8 |
| 16 | -56.183 | 0.25 | air |  |
| 17 | 67.48 | 1.83 | 1.785892 / 44.2 | element 9 |
| 18 | 18.83 | 12 | 1.496998 / 81.5 | cemented, element 10 |
| 19 | -57.135 | 4 | air |  |
| 20 | infinity | 25 | 1.516328 / 64.1 | plane plate |
| 21 | infinity | 3 | air |  |
| 22 | infinity | 3 | 1.48749 / 70.2 | plane plate |
| 23 | infinity | 0.48073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.3528E-07 | 4.7642E-10 | -4.1052E-13 | 1.098E-17 | 9.3193E-20 | -9.4722E-24 |
| 2 | -0.6 | -4.4618E-06 | -1.7205E-08 | 2.2879E-11 | -2.134E-14 | -7.7601E-17 | 5.6963E-20 |
| 3 | -112.6 | -1.8536E-05 | 3.4871E-09 | 1.6303E-11 | 9.0823E-15 | -1.9046E-17 | -3.3423E-21 |
| 4 | -0.4 | -1.4416E-05 | 2.2218E-08 | -2.0216E-12 | -1.12E-14 | 2.433E-16 | -4.1398E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 9.92766 | mm | 0.03 | printed | Table 3A in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48073 | mm | 0.15 | printed | Table 3A in text.md |
| magnification | magnification | object at the printed distance | -0.0133 |  | 0.0002 | printed | Table 3A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-BAH27, 6 S-TIH1, 10 S-BSL7, 12 S-FPL52, 13
  S-LAH65, 15 S-PHM53, 17 S-LAH51, 18 S-FPL51, 20 S-BSL7, 22 FSL3 (number of the surface, glass
  behind it). The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: FSL3. They are plane plates on the display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
