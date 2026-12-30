# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-6c
- source: US7230770B2
- example: Table 6C in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.65344
- f_number: 2.4
- half_field_deg: 47.5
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

- Object at a distance of 599.257 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.0217 | 6 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 19.1531 | 23.16647 | air | asphere |
| 3 | -198.7631 | 2.5 | 1.617998 / 63.3 | element 2 |
| 4 | 18.2449 | 30.50182 | air |  |
| 5 | infinity | 25 | air |  |
| 6 | 34.4684 | 3 | 1.805181 / 25.4 | element 3 |
| 7 | 113.4169 | 1 | air |  |
| 8 | infinity | 6.20683 | air |  |
| 9 | infinity | 10.79594 | air | stop |
| 10 | infinity | 4.2 | air |  |
| 11 | 74.9189 | 5.5 | 1.496998 / 81.5 | element 4 |
| 12 | -15.9984 | 1.2 | 1.834803 / 42.7 | cemented, element 5 |
| 13 | 59.1066 | 0.7 | air |  |
| 14 | 30.6063 | 6.6 | 1.56384 / 60.7 | element 6 |
| 15 | -30.6063 | 0.2 | air |  |
| 16 | 318.8753 | 1.2 | 1.803996 / 46.6 | element 7 |
| 17 | 16.4514 | 8.4 | 1.496998 / 81.5 | cemented, element 8 |
| 18 | -54.864 | 0.2 | air |  |
| 19 | 24.0116 | 6 | 1.496998 / 81.5 | element 9 |
| 20 | -110.2028 | 6 | air |  |
| 21 | infinity | 23 | 1.5168 / 64.17 | plane plate |
| 22 | infinity | 5.5 | air |  |
| 23 | infinity | 3 | 1.5094 / 64 | plane plate |
| 24 | infinity | 0.47998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 8.418811E-07 | 8.18624E-10 | 1.108474E-12 | -1.824174E-16 | -3.571742E-19 | 2.720491E-22 |
| 2 | -1 | 3.549935E-06 | 8.449522E-10 | -3.380142E-12 | 1.522337E-15 | 1.661974E-16 | -2.390803E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.65344 | mm | 0.02 | printed | Table 6C in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.47998 | mm | 0.15 | printed | Table 6C in text.md |
| magnification | magnification | object at the printed distance | -0.0106 |  | 0.0002 | printed | Table 6C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-PHM52, 6 S-TIH6, 11 S-FPL51, 12 S-LAH55, 14 S-BAL41,
  16 S-LAH65, 17 S-FPL51, 19 S-FPL51, 21 BK7, 23 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7, COR-7056. They are plane plates on the display
  side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
