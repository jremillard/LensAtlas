# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-5d
- source: US7230770B2
- example: Table 5D in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.81811
- f_number: 2.0
- half_field_deg: 47.4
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

- Object at a distance of 619.6 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.808 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 24.827 | 31.73394 | air | asphere |
| 3 | -93.636 | 5 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 18.5567 | 36.63995 | air | asphere |
| 5 | 145.3704 | 6.5 | 1.833995 / 37.1 | element 3 |
| 6 | -78.059 | 20.07211 | air |  |
| 7 | infinity | 30 | air |  |
| 8 | infinity | 6.22434 | air | stop |
| 9 | infinity | 5.2 | air |  |
| 10 | -88.7908 | 6.6 | 1.496998 / 81.5 | element 4 |
| 11 | -15.2122 | 1.2 | 1.833995 / 37.1 | cemented, element 5 |
| 12 | -83.8144 | 0.7 | air |  |
| 13 | 112.2493 | 6.5 | 1.617998 / 63.3 | element 6 |
| 14 | -31.5608 | 0.61279 | air |  |
| 15 | 53.004 | 1.2 | 1.7725 / 49.6 | element 7 |
| 16 | 23.2202 | 10 | 1.496998 / 81.5 | cemented, element 8 |
| 17 | -56.3548 | 0.2 | air |  |
| 18 | 29.3936 | 5.5 | 1.51742 / 52.4 | element 9 |
| 19 | 150.562 | 5.03248 | air |  |
| 20 | infinity | 16.5 | 1.5168 / 64.17 | plane plate |
| 21 | infinity | 5 | air |  |
| 22 | infinity | 3 | 1.5094 / 64 | plane plate |
| 23 | infinity | 0.48323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.573296E-06 | 1.084597E-10 | 7.507104E-14 | -3.717748E-17 | -5.67873E-20 | 2.92533E-23 |
| 2 | -1 | 2.763696E-06 | -2.069976E-09 | 1.670854E-11 | -4.259983E-15 | -1.309383E-17 | 7.756839E-21 |
| 3 | -1 | -5.272663E-06 | 6.008307E-09 | 9.992468E-13 | -7.414077E-15 | 1.731344E-17 | -3.145772E-20 |
| 4 | -1 | 7.421035E-06 | -4.357193E-08 | 1.349906E-10 | -8.954613E-14 | 2.181588E-16 | -1.027464E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.81811 | mm | 0.02 | printed | Table 5D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48323 | mm | 0.15 | printed | Table 5D in text.md |
| magnification | magnification | object at the printed distance | -0.0104 |  | 0.0002 | printed | Table 5D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAH60, 10 S-FPL51, 11 S-LAH60, 13 S-PHM52,
  15 S-LAH66, 16 S-FPL51, 18 S-NSL36, 20 BK7, 22 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7, COR-7056. They are plane plates on the display
  side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
