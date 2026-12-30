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
- Field: image heights up to 2.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4 | 2.85 | 1.6318 / 23.2 | element 1, asphere |
| 2 | -12.16 | 0.69 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | -2.23 | 0.6 | 1.8467 / 23.8 | element 2 |
| 5 | -255.53 | 0.1 | air |  |
| 6 | -39.84 | 3.26 | 1.713 / 53.9 | element 3 |
| 7 | -4.02 | 0.1 | air |  |
| 8 | 7.13 | 3.8 | 1.5101 / 56.2 | element 4 |
| 9 | -12.28 | 2.18 | air |  |
| 10 | infinity | 6.65 | 1.5163 / 64.1 | element 5 |
| 11 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.9869E-04 | -8.9242E-04 | 1.8278E-04 | -1.9134E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.19 | mm | 0.036 | printed | Table 3 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.03 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K = 1.0000 in the patent means a sphere (Fujifilm counts 1 + K); here K = 0.
- Field: the printed picture diagonal (about 30.7 inches for one meter of distance) divided by the
  magnification of about 90. The patent also prints 3.64 as the greatest height IH; rays from there
  do not pass the lens near the telecentric direction.
- The table was read by an AI from the text of the patent and traced before it was taken.
