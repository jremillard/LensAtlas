# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-7
- source: US7230770B2
- example: Table 7 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.99832
- f_number: 2.4
- half_field_deg: 45.6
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

- Object at a distance of 713.26 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.1051 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 22.0758 | 32.80226 | air | asphere |
| 3 | -69.51 | 3.5 | 1.58913 / 61.2 | element 2 |
| 4 | 33.489 | 36.78476 | air |  |
| 5 | 193 | 8.5 | 1.833995 / 37.1 | element 3 |
| 6 | -87.238 | 1 | air |  |
| 7 | infinity | 84.43506 | air |  |
| 8 | infinity | 9.4331 | air | stop |
| 9 | 59.649 | 4 | 1.496998 / 81.5 | element 4 |
| 10 | -22.786 | 1.2 | 1.833995 / 37.1 | cemented, element 5 |
| 11 | 91.44 | 1.5 | air |  |
| 12 | 1084.66 | 3.2 | 1.62229 / 53.1 | element 6 |
| 13 | -38.15 | 12.33184 | air |  |
| 14 | 110.085 | 4 | 1.496998 / 81.5 | element 7 |
| 15 | -39.875 | 0.2 | air |  |
| 16 | 32.324 | 3.5 | 1.52249 / 59.8 | element 8 |
| 17 | 156.48 | 3.2 | air |  |
| 18 | infinity | 3 | 1.52249 / 59.8 | plane plate |
| 19 | infinity | 2 | air |  |
| 20 | infinity | 25 | 1.60738 / 56.65 | plane plate |
| 21 | infinity | 4 | air |  |
| 22 | infinity | 3 | 1.5094 / 64 | plane plate |
| 23 | infinity | 0.48071 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 9.159437E-07 | -9.989874E-12 | -9.009157E-15 | -1.575391E-17 | 8.230552E-21 | 2.327705E-25 |
| 2 | -1 | 3.524965E-06 | 9.116012E-10 | 2.791581E-12 | -1.326122E-15 | -1.566026E-18 | -2.746372E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.99832 | mm | 0.021 | printed | Table 7 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48071 | mm | 0.15 | printed | Table 7 in text.md |
| magnification | magnification | object at the printed distance | -0.0093 |  | 0.0002 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-BAL35, 5 S-LAH60, 9 S-FPL51, 10 S-LAH60, 12 S-BSM22,
  14 S-FPL51, 16 S-NSL5, 18 S-NSL5, 20 SK2, 22 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: COR-7056, S-NSL5, SK2. They are plane plates on the
  display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
