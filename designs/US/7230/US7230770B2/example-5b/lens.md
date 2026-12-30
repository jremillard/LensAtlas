# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-5b
- source: US7230770B2
- example: Table 5B in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.78395
- f_number: 2.0
- half_field_deg: 47.6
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

- Object at a distance of 618.965 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.4654 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 23.6835 | 29.2629 | air | asphere |
| 3 | -74.727 | 5.5 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 17.44 | 29.38195 | air | asphere |
| 5 | 124.217 | 6.5 | 1.833995 / 37.1 | element 3 |
| 6 | -77.7762 | 26.90522 | air |  |
| 7 | infinity | 30 | air |  |
| 8 | infinity | 5.0975 | air | stop |
| 9 | infinity | 5.2 | air |  |
| 10 | 170.9967 | 7.5 | 1.496998 / 81.5 | element 4 |
| 11 | -15.5011 | 1.2 | 1.834803 / 42.7 | cemented, element 5 |
| 12 | -211.5709 | 0.7 | air |  |
| 13 | 81.2858 | 7.2 | 1.62229 / 53.1 | element 6 |
| 14 | -28.0473 | 0.5 | air |  |
| 15 | 221.0186 | 1.2 | 1.7725 / 49.6 | element 7 |
| 16 | 20.8955 | 9.5 | 1.496998 / 81.5 | cemented, element 8 |
| 17 | -62.9428 | 0.2 | air |  |
| 18 | 24.9626 | 7.2 | 1.48749 / 70.2 | element 9 |
| 19 | -298.2141 | 6.5 | air |  |
| 20 | infinity | 16.5 | 1.5168 / 64.17 | plane plate |
| 21 | infinity | 5 | air |  |
| 22 | infinity | 3 | 1.5094 / 64 | plane plate |
| 23 | infinity | 0.48302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.648991E-06 | 1.655879E-10 | 9.524199E-14 | -2.780989E-17 | -4.53945E-20 | 2.788191E-23 |
| 2 | -1 | 1.649921E-06 | -6.886888E-10 | 1.581826E-11 | -3.767076E-15 | -9.937468E-18 | 1.191421E-20 |
| 3 | -1 | -5.400523E-06 | 4.698744E-09 | 6.843361E-13 | -6.065264E-15 | 2.170843E-17 | -3.502293E-20 |
| 4 | -1 | 4.376637E-06 | -4.418084E-08 | 1.30032E-10 | -1.313411E-13 | 1.437826E-16 | -4.881906E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.78395 | mm | 0.02 | printed | Table 5B in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48302 | mm | 0.15 | printed | Table 5B in text.md |
| magnification | magnification | object at the printed distance | -0.0104 |  | 0.0002 | printed | Table 5B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAH60, 10 S-FPL51, 11 S-LAH55, 13 S-BSM22,
  15 S-LAH66, 16 S-FPL51, 18 S-FSL5, 20 BK7, 22 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7, COR-7056. They are plane plates on the display
  side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
