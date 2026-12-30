# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-4
- source: US7230770B2
- example: Table 4 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.74119
- f_number: 2.0
- half_field_deg: 47.8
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

- Object at a distance of 619.126 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 447.5631 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 18.9921 | 24.42521 | air | asphere |
| 3 | -98.796 | 5 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 25.7576 | 18.2015 | air | asphere |
| 5 | -238.2862 | 2.8 | 1.617998 / 63.3 | element 3 |
| 6 | 46.197 | 10 | 1.833995 / 37.1 | cemented, element 4 |
| 7 | -66.8182 | 29.35394 | air |  |
| 8 | infinity | 30 | air |  |
| 9 | infinity | 4.81498 | air | stop |
| 10 | infinity | 5.7 | air |  |
| 11 | 748.1551 | 6.8 | 1.496998 / 81.5 | element 5 |
| 12 | -14.4385 | 1.2 | 1.803996 / 46.6 | cemented, element 6 |
| 13 | 410.3233 | 0.2 | air |  |
| 14 | 52.548 | 6.8 | 1.617719 / 49.8 | element 7 |
| 15 | -26.1804 | 0.2 | air |  |
| 16 | -3176.878 | 1.2 | 1.803996 / 46.6 | element 8 |
| 17 | 19.7141 | 9 | 1.496998 / 81.5 | cemented, element 9 |
| 18 | -45.6452 | 0.2 | air |  |
| 19 | 27.0537 | 6.5 | 1.518227 / 58.9 | element 10 |
| 20 | -105.1618 | 4 | air |  |
| 21 | infinity | 30.5 | 1.5168 / 64.17 | plane plate |
| 22 | infinity | 4 | air |  |
| 23 | infinity | 3 | 1.48749 / 70.2 | plane plate |
| 24 | infinity | 0.43488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.1969E-06 | 2.9936E-11 | -2.6514E-15 | -2.0313E-17 | -5.2891E-20 | 2.9129E-23 |
| 2 | -1 | 3.5159E-07 | 2.7713E-09 | 1.9561E-11 | 6.0035E-15 | -1.2653E-17 | -1.1696E-20 |
| 3 | -1 | -7.51E-06 | 8.6419E-09 | 1.4519E-11 | -2.3027E-14 | -2.9317E-17 | 3.9803E-20 |
| 4 | -1 | 8.6601E-06 | -2.9508E-08 | 1.1144E-10 | 3.5937E-14 | -5.556E-16 | 4.6766E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.74119 | mm | 0.02 | printed | Table 4 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.43488 | mm | 0.15 | printed | Table 4 in text.md |
| magnification | magnification | object at the printed distance | -0.0104 |  | 0.0002 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-PHM52, 6 S-LAH60, 11 S-FPL51, 12 S-LAH65,
  14 S-BSM28, 16 S-LAH65, 17 S-FPL51, 19 S-NSL3, 21 BK7, 23 S-FSL5 (number of the surface, glass
  behind it). The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7. They are plane plates on the display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
