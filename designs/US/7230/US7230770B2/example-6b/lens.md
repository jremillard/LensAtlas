# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-6b
- source: US7230770B2
- example: Table 6B in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.76732
- f_number: 2.4
- half_field_deg: 47.0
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

- Object at a distance of 598.901 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.9391 | 5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 22.8728 | 26.17379 | air | asphere |
| 3 | 30382.74 | 2.5 | 1.833995 / 37.1 | element 2 |
| 4 | 16.7146 | 29.75796 | air |  |
| 5 | infinity | 25 | air |  |
| 6 | 40.435 | 3.5 | 1.84666 / 23.8 | element 3 |
| 7 | -2552.324 | 1 | air |  |
| 8 | infinity | 1.86601 | air |  |
| 9 | infinity | 11.86539 | air | stop |
| 10 | infinity | 5.2 | air |  |
| 11 | 263.2549 | 5 | 1.48749 / 70.2 | element 4 |
| 12 | -18.7263 | 1.2 | 1.833995 / 37.1 | cemented, element 5 |
| 13 | 42.7349 | 0.7 | air |  |
| 14 | 28.576 | 6.5 | 1.496998 / 81.5 | element 6 |
| 15 | -36.7839 | 0.2 | air |  |
| 16 | 55.3202 | 1.2 | 1.833995 / 37.1 | element 7 |
| 17 | 16.7641 | 8.9 | 1.496998 / 81.5 | cemented, element 8 |
| 18 | -81.5454 | 0.2 | air |  |
| 19 | 24.7515 | 7 | 1.496998 / 81.5 | element 9 |
| 20 | -106.6722 | 6 | air |  |
| 21 | infinity | 23 | 1.5168 / 64.17 | plane plate |
| 22 | infinity | 5.5 | air |  |
| 23 | infinity | 3 | 1.5094 / 64 | plane plate |
| 24 | infinity | 0.48246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.473936E-06 | 1.384807E-09 | 7.998037E-13 | -2.162996E-16 | -2.297162E-19 | 4.067107E-22 |
| 2 | -1 | 1.577617E-06 | 2.081115E-09 | 1.79232E-13 | 1.283889E-14 | 1.843717E-17 | -4.317552E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.76732 | mm | 0.02 | printed | Table 6B in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48246 | mm | 0.15 | printed | Table 6B in text.md |
| magnification | magnification | object at the printed distance | -0.0107 |  | 0.0002 | printed | Table 6B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-LAH60, 6 S-TIH53, 11 S-FSL5, 12 S-LAH60, 14 S-FPL51,
  16 S-LAH60, 17 S-FPL51, 19 S-FPL51, 21 BK7, 23 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7, COR-7056. They are plane plates on the display
  side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
