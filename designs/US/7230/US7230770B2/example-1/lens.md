# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-1
- source: US7230770B2
- example: Table 1 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.0787
- f_number: 2.39
- half_field_deg: 46.8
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

- Object at a distance of 757.659 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.2403 | 4.67 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 21.0583 | 27.64496 | air | asphere |
| 3 | -683.1154 | 4 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 22.0582 | 43.41221 | air | asphere |
| 5 | 283.8626 | 8 | 1.756995 / 47.8 | element 3 |
| 6 | -69.0131 | 33.34872 | air |  |
| 7 | infinity | 24.363 | air |  |
| 8 | infinity | 6 | air | stop |
| 9 | infinity | 15.43399 | air |  |
| 10 | -225.2536 | 8.6 | 1.496998 / 81.5 | element 4 |
| 11 | -17.746 | 1.4 | 1.78798 / 47.3 | cemented, element 5 |
| 12 | -42.0341 | 3.67465 | air |  |
| 13 | 47.7023 | 8.5 | 1.496998 / 81.5 | element 6 |
| 14 | -50.3413 | 0.3 | air |  |
| 15 | 51 | 1.7 | 1.78798 / 47.3 | element 7 |
| 16 | 19.1644 | 12 | 1.496998 / 81.5 | cemented, element 8 |
| 17 | -79.236 | 3.73 | air |  |
| 18 | infinity | 25 | 1.516328 / 64.1 | plane plate |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 3 | 1.48749 / 70.2 | plane plate |
| 21 | infinity | 5.77146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6329E-07 | 8.8081E-10 | -5.7917E-13 | -9.2387E-17 | 1.4153E-19 | -2.7383E-23 |
| 2 | -0.6 | 1.7372E-06 | -1.4922E-09 | 6.9657E-12 | 4.7138E-15 | -1.014E-17 | -1.2935E-20 |
| 3 | -112.6 | -4.9706E-06 | -2.3089E-09 | 4.129E-12 | 6.3611E-15 | -8.5788E-18 | 4.9547E-22 |
| 4 | -0.4 | -9.5107E-06 | -1.1104E-08 | -2.1062E-12 | 2.8865E-14 | 3.7704E-17 | -1.079E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.0787 | mm | 0.03 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 5.77146 | mm | 0.15 | printed | Table 1 in text.md |
| magnification | magnification | object at the printed distance | -0.0127 |  | 0.0002 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAM54, 10 S-FPL51, 11 S-LAH64, 13 S-FPL51,
  15 S-LAH64, 16 S-FPL51, 18 S-BSL7, 20 FSL3 (number of the surface, glass behind it). The indices
  and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: FSL3. They are plane plates on the display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
