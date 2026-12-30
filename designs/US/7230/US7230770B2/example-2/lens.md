# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-2
- source: US7230770B2
- example: Table 2 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.2394
- f_number: 2.39
- half_field_deg: 46.2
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

- Object at a distance of 678.85 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.4304 | 5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 18.5443 | 24.93 | air | asphere |
| 3 | -130.7688 | 6 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 38.0111 | 39.84 | air | asphere |
| 5 | 160.122 | 12.2 | 1.761997 / 40.1 | element 3 |
| 6 | -40.998 | 3.1 | 1.740764 / 27.8 | cemented, element 4 |
| 7 | -75.739 | 26.89 | air |  |
| 8 | infinity | 23.8 | air |  |
| 9 | infinity | 6 | air | stop |
| 10 | infinity | 16.71 | air |  |
| 11 | -143.472 | 8.2 | 1.496998 / 81.5 | element 5 |
| 12 | -17.197 | 1.59 | 1.78798 / 47.3 | cemented, element 6 |
| 13 | -39.448 | 2.5 | air |  |
| 14 | 40.186 | 8 | 1.617998 / 63.3 | element 7 |
| 15 | -75.719 | 0.3 | air |  |
| 16 | 68.618 | 1.84 | 1.799512 / 42.2 | element 8 |
| 17 | 18.246 | 12.5 | 1.496998 / 81.5 | cemented, element 9 |
| 18 | -59.637 | 3.942 | air |  |
| 19 | infinity | 25 | 1.516328 / 64.1 | plane plate |
| 20 | infinity | 3 | air |  |
| 21 | infinity | 3 | 1.48749 / 70.2 | plane plate |
| 22 | infinity | 0.483 | air |  |
| 23 | infinity | 0.00073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.6442E-06 | 2.2304E-10 | -6.6167E-13 | 1.7362E-16 | 1.34E-19 | -3.9567E-23 |
| 2 | -0.6 | -5.0929E-06 | -1.2402E-08 | 2.1502E-11 | -1.3932E-14 | -9.7603E-17 | 9.3406E-20 |
| 3 | -112.6 | -1.8351E-05 | 9.1143E-09 | 1.7214E-11 | -8.5963E-15 | -1.3592E-17 | 8.3751E-21 |
| 4 | -0.4 | -3.9702E-06 | 6.542E-09 | 2.3357E-11 | 4.2269E-14 | -8.6816E-17 | 4.1483E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.2394 | mm | 0.031 | printed | Table 2 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.00073 | mm | 0.15 | printed | Table 2 in text.md |
| magnification | magnification | object at the printed distance | -0.0144 |  | 0.0002 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-LAM55, 6 S-TIH13, 11 S-FPL51, 12 S-LAH64,
  14 S-PHM52, 16 S-LAH52, 17 S-FPL51, 19 S-BSL7, 21 S-FSL5 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
