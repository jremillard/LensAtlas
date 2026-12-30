# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-6d
- source: US7230770B2
- example: Table 6D in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.65342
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

- Object at a distance of 599.367 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.717 | 6 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 19.0387 | 22.51327 | air | asphere |
| 3 | -121.8806 | 2.5 | 1.617998 / 63.3 | element 2 |
| 4 | 19.0748 | 31.20149 | air |  |
| 5 | infinity | 25 | air |  |
| 6 | 34.9195 | 3 | 1.74949 / 35.3 | element 3 |
| 7 | -765.9801 | 1 | air |  |
| 8 | infinity | 12.03295 | air |  |
| 9 | infinity | 4.84309 | air | stop |
| 10 | infinity | 4.2 | air |  |
| 11 | -58.0139 | 5.5 | 1.496998 / 81.5 | element 4 |
| 12 | -12.1448 | 1.2 | 1.834803 / 42.7 | cemented, element 5 |
| 13 | 73.8194 | 0.7 | air |  |
| 14 | 28.6152 | 6.6 | 1.516328 / 64.1 | element 6 |
| 15 | -23.2712 | 0.2 | air |  |
| 16 | 1156.768 | 1.2 | 1.78798 / 47.3 | element 7 |
| 17 | 15.5959 | 8.4 | 1.496998 / 81.5 | cemented, element 8 |
| 18 | -34.4229 | 0.2 | air |  |
| 19 | 23.5315 | 6 | 1.48749 / 70.2 | element 9 |
| 20 | -71.5408 | 6 | air |  |
| 21 | infinity | 23 | 1.5168 / 64.17 | plane plate |
| 22 | infinity | 5.5 | air |  |
| 23 | infinity | 3 | 1.5094 / 64 | plane plate |
| 24 | infinity | 0.48285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 6.23856E-07 | 3.81828E-10 | 1.184364E-12 | 1.094879E-16 | -4.929732E-19 | 2.753405E-22 |
| 2 | -1 | 3.167735E-06 | -2.052266E-09 | -7.71805E-12 | -5.983693E-15 | 1.775379E-16 | -2.343006E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 6.65342 | mm | 0.02 | printed | Table 6D in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48285 | mm | 0.15 | printed | Table 6D in text.md |
| magnification | magnification | object at the printed distance | -0.0106 |  | 0.0002 | printed | Table 6D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-PHM52, 6 S-LAM7, 11 S-FPL51, 12 S-LAH55, 14 S-BSL7,
  16 S-LAH64, 17 S-FPL51, 19 S-FSL5, 21 BK7, 23 COR-7056 (number of the surface, glass behind it).
  The indices and Abbe numbers here are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: BK7, COR-7056. They are plane plates on the display
  side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
