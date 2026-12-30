# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-5a
- source: US7230770B2
- example: Table 5A in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.3977
- f_number: 2.3
- half_field_deg: 43.0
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

- Object at a distance of 1030.09 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.4987 | 5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 21.2987 | 31.9683 | air | asphere |
| 3 | -115.7431 | 2.4 | 1.602999 / 65.4 | element 2 |
| 4 | 26.9381 | 35.74898 | air |  |
| 5 | 62.8213 | 6 | 1.72047 / 34.7 | element 3 |
| 6 | -160.5358 | 22 | air |  |
| 7 | infinity | 17.28601 | air |  |
| 8 | infinity | 1.79865 | air | stop |
| 9 | infinity | 10 | air |  |
| 10 | -118.9178 | 7 | 1.496998 / 81.5 | element 4 |
| 11 | -19.5721 | 1.4 | 1.834803 / 42.7 | cemented, element 5 |
| 12 | -53.8513 | 10.16336 | air |  |
| 13 | 197.4438 | 6.08204 | 1.496998 / 81.5 | element 6 |
| 14 | -45.2466 | 0.3 | air |  |
| 15 | 206.2564 | 1.8 | 1.7725 / 49.6 | element 7 |
| 16 | 36.4127 | 8.03756 | 1.496998 / 81.5 | cemented, element 8 |
| 17 | -76.5915 | 0.3 | air |  |
| 18 | 42.4284 | 5.8 | 1.496998 / 81.5 | element 9 |
| 19 | -349.1355 | 3 | air |  |
| 20 | infinity | 27 | 1.516328 / 64.1 | plane plate |
| 21 | infinity | 4.24 | 1.92286 / 21.3 | cemented |
| 22 | infinity | 20 | 1.84666 / 23.9 | cemented |
| 23 | infinity | 0.25 | 1.541 / 47.9 | cemented |
| 24 | infinity | 0.1 | air |  |
| 25 | infinity | 0.5 | 1.835 / 47.3 | plane plate |
| 26 | infinity | 0.44 | 1.58547 / 29.9 | cemented |
| 27 | infinity | 2 | air |  |
| 28 | infinity | 1.1 | 1.516328 / 64.1 | plane plate |
| 29 | infinity | 0.00328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.744 | -6.487848E-06 | 5.692129E-09 | -9.02904E-13 | -2.78973E-15 | 1.96219E-18 | -4.460521E-22 |
| 2 | -0.8809 | -4.916666E-06 | -1.933047E-09 | 1.627059E-11 | 6.612435E-15 | -4.638377E-17 | 2.784981E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 11.3977 | mm | 0.034 | printed | Table 5A in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.00328 | mm | 0.15 | printed | Table 5A in text.md |
| magnification | magnification | object at the printed distance | -0.0107 |  | 0.0002 | printed | Table 5A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 S-PHM53, 5 S-NBH8, 10 S-FPL51, 11 S-LAH55, 13 S-FPL51,
  15 S-LAH66, 16 S-FPL51, 18 S-FPL51, 20 S-BSL7, 21 PBH71, 22 PBH56, 23 541479, 25 835473, 26
  POLYCARB, 28 S-BSL7 (number of the surface, glass behind it). The indices and Abbe numbers here
  are those of table 9 of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- Not in table 9, taken from glass catalogs: 541479, 835473, PBH56, PBH71, POLYCARB. They are plane
  plates on the display side.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
