# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-8
- source: US7230770B2
- example: Table 8 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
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

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 9.8215 | 544.12 | 2.35 | 45.6 | 11.286 | 3.382 | 0.43984 |
| 2 | 9.8203 | 648.34 | 2.35 | 45.6 | 11.313 | 3.355 | 0.44021 |
| 3 | 9.8193 | 778.71 | 2.35 | 45.6 | 11.336 | 3.332 | 0.4401 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.1989 | 4.5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 18.84932 | 23.63 | air | asphere |
| 3 | -60.368 | 2.2 | 1.744 / 44.8 | element 2 |
| 4 | 36.41 | 14.89 | air |  |
| 5 | 118.802 | 8.41 | 1.74949 / 35.3 | element 3 |
| 6 | -57.29 | 20.02 | air |  |
| 7 | infinity | 38.56 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 54.12 | 6.97 | 1.496998 / 81.5 | element 4 |
| 10 | -24.896 | 2.97 | 1.7725 / 49.6 | cemented, element 5 |
| 11 | -47.77 | 17.99 | air |  |
| 12 | 55.935 | 1.98 | 1.84666 / 23.8 | element 6 |
| 13 | 28.708 | 1.87 | air |  |
| 14 | 32.324 | 5.92 | 1.496998 / 81.5 | element 7 |
| 15 | -93.672 | 0.94 | air |  |
| 16 | 37.005 | 4.69 | 1.48749 / 70.2 | element 8 |
| 17 | -599.472 | d17 | air |  |
| 18 | infinity | 24 | 1.516328 / 64.1 | plane plate |
| 19 | infinity | 4 | air |  |
| 20 | infinity | 3 | 1.48749 / 70.2 | plane plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.024 | 5.403579E-06 | -7.515931E-09 | 4.387823E-12 | 3.086128E-15 | -4.918884E-18 | 1.752408E-21 |
| 2 | -0.53171 | 3.328325E-06 | 1.202511E-08 | -8.461645E-11 | 7.278228E-14 | 2.596786E-16 | -4.23094E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.8215 | mm | 0.029 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 9.8203 | mm | 0.029 | printed | Table 8 in text.md |
| f_3 | focal length | position 3 | 9.8193 | mm | 0.029 | printed | Table 8 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.43984 | mm | 0.15 | printed | Table 8 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.44021 | mm | 0.15 | printed | Table 8 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 0.4401 | mm | 0.15 | printed | Table 8 in text.md |
| magnification_1 | magnification | position 1 | -0.0171 |  | 0.0002 | printed | Table 8 in text.md |
| magnification_2 | magnification | position 2 | -0.0145 |  | 0.0002 | printed | Table 8 in text.md |
| magnification_3 | magnification | position 3 | -0.0121 |  | 0.0002 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-LAM2, 5 S-LAM7, 9 S-FPL51, 10 S-LAH66, 12 S-TIH53, 14
  S-FPL51, 16 S-FSL5, 18 S-BSL7, 20 S-FSL5 (number of the surface, glass behind it). The indices and
  Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
