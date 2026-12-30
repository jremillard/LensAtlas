# Compact projection lens, 7.2 mm, example 3

- lens: US8947792B2/example-3
- source: US8947792B2
- example: Table 3 in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.19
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
| 1 | 11.4 | 2.85 | 1.6318 / 23.2 | element 1, asphere |
| 2 | -12.16 | 0.69 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | -2.23 | 0.6 | 1.8467 / 23.8 | element 2 |
| 5 | -255.53 | 0.1 | air |  |
| 6 | -39.84 | 3.26 | 1.713 / 53.9 | element 3 |
| 7 | -4.02 | 0.1 | air |  |
| 8 | 7.13 | 3.8 | 1.5101 / 56.2 | element 4, asphere |
| 9 | -12.28 | 2.18 | air | asphere |
| 10 | infinity | 6.65 | 1.5163 / 64.1 | element 5 |
| 11 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.9869E-04 | -8.9242E-04 | 1.8278E-04 | -1.9134E-05 |
| 2 | 0 | -3.4793E-03 | -1.3030E-03 | 4.6712E-04 | -8.2445E-05 |
| 8 | 0 | -3.5810E-04 | -2.7165E-05 | 1.1229E-06 | -3.3501E-08 |
| 9 | 0 | 9.0945E-04 | -3.4104E-05 | 8.1759E-07 | -2.0735E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.19 | mm | 0.036 | printed | Table 3 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.03 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K = 1.0000 in the patent means a sphere (Fujifilm counts 1 + K); here K = 0.
- Field: 3.64 mm is the printed greatest height IH of the picture on the display side.
- The table was read by an AI from the text of the patent and traced before it was taken.
