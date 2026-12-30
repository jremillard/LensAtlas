# Projection lens for flat display panels, wide angle

- lens: US7230770B2/example-3b
- source: US7230770B2
- example: Table 3B in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.44
- f_number: 2.0
- half_field_deg: 47.3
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

- Object at a distance of 652.936 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.1257 | 5 | 1.491738 / 57.4 | element 1, asphere |
| 2 | 20.9729 | 25.17902 | air | asphere |
| 3 | -487.0656 | 7 | 1.491738 / 57.4 | element 2, asphere |
| 4 | 24.7445 | 36.49893 | air | asphere |
| 5 | 312.8584 | 17 | 1.723416 / 37.9 | element 3 |
| 6 | -31.9325 | 3 | 1.728245 / 28.4 | cemented, element 4 |
| 7 | -58.8083 | 25.92929 | air |  |
| 8 | infinity | 24 | air |  |
| 9 | infinity | 8.5 | air | stop |
| 10 | infinity | 15.55149 | air |  |
| 11 | -180 | 4 | 1.496998 / 81.5 | element 5 |
| 12 | -68.8387 | 0.82098 | air |  |
| 13 | -160 | 8.8 | 1.496998 / 81.5 | element 6 |
| 14 | -21.5804 | 1.4 | 1.834803 / 42.7 | cemented, element 7 |
| 15 | -56.2356 | 0.3 | air |  |
| 16 | 45.2733 | 9 | 1.620409 / 60.3 | element 8 |
| 17 | -91.0958 | 0.3 | air |  |
| 18 | 56 | 1.7 | 1.834803 / 42.7 | element 9 |
| 19 | 20.3047 | 13.5 | 1.496998 / 81.5 | cemented, element 10 |
| 20 | -69.6734 | 3.5 | air |  |
| 21 | infinity | 1.5 | 1.516328 / 64.1 | plane plate |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 25 | 1.58913 / 61.2 | plane plate |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 1.5 | 1.516328 / 64.1 | plane plate |
| 26 | infinity | 2.55 | air |  |
| 27 | infinity | 0.7 | 1.516328 / 64.1 | plane plate |
| 28 | infinity | 0.48081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.1118E-06 | 7.0652E-10 | -3.8482E-13 | -1.364E-16 | 6.7221E-20 | 1.2999E-23 |
| 2 | -0.6 | -2.1782E-06 | -2.2941E-09 | 7.549E-12 | 7.2025E-15 | -1.4488E-17 | -2.032E-20 |
| 3 | -112.6 | -8.0401E-06 | 3.8691E-09 | 3.2911E-12 | -6.4601E-15 | -1.6056E-17 | 1.6963E-20 |
| 4 | -0.4 | -3.7959E-06 | 6.5386E-09 | -2.1568E-11 | 3.2886E-14 | 6.253E-18 | -6.8868E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 10.44 | mm | 0.031 | printed | Table 3B in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0.48081 | mm | 0.15 | printed | Table 3B in text.md |
| magnification | magnification | object at the printed distance | -0.0152 |  | 0.0002 | printed | Table 3B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints glass names: 1 ACRYLIC, 3 ACRYLIC, 5 S-BAH28, 6 S-TIH10, 11 S-FPL51, 13 S-FPL51,
  14 S-LAH55, 16 S-BSM16, 18 S-LAH55, 19 S-FPL51, 21 S-BSL7, 23 S-BAL35, 25 S-BSL7, 27 S-BSL7
  (number of the surface, glass behind it). The indices and Abbe numbers here are those of table 9
  of the patent, for the d line.
- The patent calculates its focal lengths for the e line (546.1 nm). With the catalog indices at the
  e line all printed first order values follow to 0.02 %; with the d line the focal length is about
  0.04 % longer.
- The image distance contains the focal shift that the patent chose, up to 0.07 mm in front of the
  paraxial image. The half field is calculated from the printed object height and object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
