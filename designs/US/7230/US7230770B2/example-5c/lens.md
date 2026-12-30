# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-5c
- source: US7230770B2
- example: Table 5C in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.02569
- f_number: 2.4
- half_field_deg: 45.5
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

- Object at a distance of 614.188 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 359.6287 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 22.9087 | 33.97886 | air | asphere |
| 3 | -77.597 | 6.5 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 26.5091 | 28.88589 | air | asphere |
| 5 | 259.5916 | 9 | 1.833995 / 37.1 | element 3 |
| 6 | -69.761 | 1 | air |  |
| 7 | infinity | 82.7815 | air |  |
| 8 | infinity | 10.49429 | air | stop |
| 9 | -126.309 | 4 | 1.48749 / 70.2 | element 4 |
| 10 | -17.7188 | 1.2 | 1.833995 / 37.1 | cemented, element 5 |
| 11 | -141.5408 | 1 | air |  |
| 12 | 327.7284 | 3.5 | 1.62229 / 53.1 | element 6 |
| 13 | -30.9934 | 10.14421 | air |  |
| 14 | 55.8765 | 1.2 | 1.7725 / 49.6 | element 7 |
| 15 | 26.8653 | 5.5 | 1.48749 / 70.2 | cemented, element 8 |
| 16 | -75.5073 | 0.2 | air |  |
| 17 | 31.6739 | 4.5 | 1.48749 / 70.2 | element 9 |
| 18 | -209.7605 | 4.24 | air |  |
| 19 | infinity | 25 | 1.60738 / 56.65 | plane plate |
| 20 | infinity | 4.24 | air |  |
| 21 | infinity | 3 | 1.52249 / 59.8 | plane plate |
| 22 | infinity | 0 | air |  |
| 23 | infinity | 3 | 1.5094 / 64 | plane plate |
| 24 | infinity | 0.00011 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.528519E-06 | 3.448567E-12 | -4.292583E-14 | -3.619658E-17 | -1.701987E-20 | 1.314269E-23 |
| 2 | -1 | 2.109818E-06 | 3.023642E-09 | 9.492966E-12 | -1.157716E-15 | -3.565703E-18 | 4.268935E-21 |
| 3 | -1 | -2.425213E-06 | 5.080445E-09 | 2.418222E-12 | -6.174929E-15 | -2.645332E-18 | -5.539453E-21 |
| 4 | -1 | 2.375087E-06 | -2.036229E-08 | 7.245023E-11 | -9.508187E-14 | -3.796912E-17 | 1.020897E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.02569 | mm | 0.021 | printed | Table 5C in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.00011 | mm | 0.15 | printed | Table 5C in text.md |
| magnification | magnification | object at the printed distance | -0.0108 |  | 0.0002 | printed | Table 5C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAH60, 9 S-FSL5, 10 S-LAH60, 12 S-BSM22,
  14 S-LAH66, 15 S-FSL5, 17 S-FSL5, 19 SK2, 21 S-NSL5, 23 COR-7056 (number of the surface, glass
  behind it). The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: COR-7056, S-NSL5, SK2. They are plane plates on the
  display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
