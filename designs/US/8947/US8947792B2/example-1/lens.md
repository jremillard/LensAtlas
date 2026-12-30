# Compact projection lens, 7.2 mm, example 1

- lens: US8947792B2/example-1
- source: US8947792B2
- example: Table 1 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 7.2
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
| 1 | 14.62 | 1.97 | 1.6336 / 23.6 | element 1, asphere |
| 2 | -10.72 | 1.32 | air | asphere |
| 3 | infinity | 0.8 | air | stop |
| 4 | -2.5 | 0.6 | 1.8467 / 23.8 | element 2 |
| 5 | infinity | 0.1 | air |  |
| 6 | -32.99 | 3.72 | 1.7292 / 54.7 | element 3 |
| 7 | -4.43 | 0.1 | air |  |
| 8 | 7.18 | 4.12 | 1.5101 / 56.2 | element 4, asphere |
| 9 | -13.44 | 2.37 | air | asphere |
| 10 | infinity | 6.1 | 1.6385 / 55.4 | element 5 |
| 11 | infinity | 0.4 | 1.4875 / 70.2 | cemented, element 6 |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.0522E-05 | 0 | -2.1713E-03 | 1.0645E-03 | 1.2716E-04 | -2.0240E-04 | 2.7888E-05 | 0 | 0 |
| 2 | 0 | -5.0189E-03 | 0 | 2.3076E-03 | -1.9805E-03 | -1.0892E-04 | 4.5598E-04 | -1.0471E-04 | 0 | 0 |
| 8 | 0 | -5.5378E-04 | 1.3756E-04 | -7.2296E-05 | 1.0758E-05 | 1.1263E-06 | -3.4737E-07 | -4.5875E-08 | 1.2692E-08 | -4.1538E-10 |
| 9 | 0 | 6.7181E-04 | -1.2216E-05 | -8.6767E-06 | -4.0784E-06 | 7.7699E-07 | 1.5478E-07 | -2.5932E-08 | -9.1712E-09 | 1.5781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.2 | mm | 0.036 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.03 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 5 is printed with the radius 0.00. It is a plane; then the focal
  length is 7.203 mm (printed 7.20) and the image falls on the printed place.
- K = 1.0000 in the patent means a sphere (Fujifilm counts 1 + K); here K = 0.
- Field: 3.64 mm is the printed greatest height IH of the picture on the display side.
- The table was read by an AI from the text of the patent and traced before it was taken.
