# Compact projection lens, 7.2 mm, example 2

- lens: US8947792B2/example-2
- source: US8947792B2
- example: Table 2 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.15
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a pocket projector, 4 elements with two aspheric lenses, and a prism. By
FUJIFILM Corporation, from the patent "Projection lens and projection-type display apparatus using
the lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 650 from surface 1.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 3.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.71 | 2.82 | 1.6336 / 23.6 | element 1, asphere |
| 2 | -26.17 | 0.57 | air | asphere |
| 3 | infinity | 0.9 | air | stop |
| 4 | -2.14 | 0.6 | 1.8467 / 23.8 | element 2 |
| 5 | 22.73 | 3.33 | 1.7725 / 49.6 | cemented, element 3 |
| 6 | -4.38 | 0.1 | air |  |
| 7 | 6.97 | 4.86 | 1.5101 / 56.2 | element 4, asphere |
| 8 | -9.7 | 2.61 | air | asphere |
| 9 | infinity | 6.1 | 1.6385 / 55.4 | element 5 |
| 10 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.5026E-03 | -7.2914E-04 | 0 | 1.5000E-04 | 0 | -1.6788E-05 | 0 | 0 |
| 2 | 0 | -3.9738E-03 | -1.8621E-03 | 0 | 6.1335E-04 | 0 | -1.2238E-04 | 0 | 0 |
| 7 | 0 | -4.9174E-04 | -1.3047E-05 | 1.0378E-07 | 5.6222E-07 | 3.9970E-09 | -1.1084E-08 | 2.0392E-09 | -5.9369E-10 |
| 8 | 0 | 9.9618E-04 | -9.6471E-06 | -1.9894E-06 | 2.5470E-07 | 7.2949E-08 | 6.7227E-09 | 6.7573E-10 | -8.0647E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.15 | mm | 0.036 | printed | Table 2 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.03 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K = 1.0000 in the patent means a sphere (Fujifilm counts 1 + K); here K = 0.
- Field: 3.64 mm is the printed greatest height IH of the picture on the display side.
- The table was read by an AI from the text of the patent and traced before it was taken.
