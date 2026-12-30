# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-5e
- source: US7230770B2
- example: Table 5E in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.04277
- f_number: 2.4
- half_field_deg: 45.4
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

- Object at a distance of 614.209 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.0907 | 6.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 23.9799 | 34.31563 | air | asphere |
| 3 | -71.6814 | 5.5 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 25.4075 | 32.89334 | air | asphere |
| 5 | 153.8035 | 8 | 1.833995 / 37.1 | element 3 |
| 6 | -88.6562 | 1 | air |  |
| 7 | infinity | 79.06017 | air |  |
| 8 | infinity | 8.9597 | air | stop |
| 9 | -146.6234 | 4.5 | 1.48749 / 70.2 | element 4 |
| 10 | -19.5596 | 1.2 | 1.833995 / 37.1 | cemented, element 5 |
| 11 | -125.0379 | 1 | air |  |
| 12 | -195.1786 | 4 | 1.62229 / 53.1 | element 6 |
| 13 | -34.4484 | 8.68541 | air |  |
| 14 | 49.6446 | 1.2 | 1.833995 / 37.1 | element 7 |
| 15 | 29.6029 | 7.5 | 1.48749 / 70.2 | cemented, element 8 |
| 16 | -60.8387 | 0.2 | air |  |
| 17 | 32.0703 | 6 | 1.48749 / 70.2 | element 9 |
| 18 | -220.3389 | 4.24 | air |  |
| 19 | infinity | 25 | 1.60738 / 56.65 | plane plate |
| 20 | infinity | 4.24 | air |  |
| 21 | infinity | 3 | 1.52249 / 59.8 | plane plate |
| 22 | infinity | 0 | air |  |
| 23 | infinity | 3 | 1.5094 / 64 | plane plate |
| 24 | infinity | 0.00059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.348371E-06 | 1.492361E-11 | -3.574956E-15 | -1.712115E-17 | -1.443669E-20 | 9.167589E-24 |
| 2 | -1 | 1.702046E-06 | 9.691752E-10 | 8.188587E-12 | -2.523602E-15 | -4.950958E-18 | 2.623718E-21 |
| 3 | -1 | -3.434067E-06 | 4.490748E-09 | -3.256203E-13 | -5.771461E-15 | 3.728715E-18 | -2.842311E-21 |
| 4 | -1 | 3.543911E-06 | -2.21963E-08 | 7.69145E-11 | -8.934695E-14 | -4.171831E-17 | 9.807816E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.04277 | mm | 0.021 | printed | Table 5E in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.00059 | mm | 0.15 | printed | Table 5E in text.md |
| magnification | magnification | object at the printed distance | -0.0108 |  | 0.0002 | printed | Table 5E in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAH60, 9 S-FSL5, 10 S-LAH60, 12 S-BSM22,
  14 S-LAH60, 15 S-FSL5, 17 S-FSL5, 19 SK2, 21 S-NSL5, 23 COR-7056 (number of the surface, glass
  behind it). The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: COR-7056, S-NSL5, SK2. They are plane plates on the
  display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
