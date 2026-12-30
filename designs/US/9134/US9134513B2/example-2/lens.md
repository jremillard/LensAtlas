# Projection lens for a microparticle device, 5 elements, 19.82 mm

- lens: US9134513B2/example-2
- source: US9134513B2
- example: Example 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 19.82
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a microparticle device by ITRI from the patent "Projection lens, projection
device and optically-induced microparticle device". It has 5 elements with 4 aspheric surfaces. The
focal length is 19.82 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | 18.20013 | 7 | 1.72 / 38.0 | asphere |
| 3 | 7.9759 | 16.10581 | air | asphere |
| 4 | 16.35992 | 7.000469 | 1.73 / 54.7 |  |
| 5 | -93.8475 | 0.954016 | air |  |
| 6 | infinity | 11.78154 | air | stop |
| 7 | -8.19784 | 2.146288 | 1.78 / 25.7 |  |
| 8 | 59.29547 | 5.736609 | 1.68 / 54.9 |  |
| 9 | -17.3499 | 0.1 | air |  |
| 10 | 24.58653 | 6.368737 | 1.53 / 56 | asphere |
| 11 | -16.1125 | 19.86221 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.038328 | 0 | 0 |
| 3 | -0.6523937 | 0 | 0 |
| 10 | -5.70823 | 6.02E-07 | -2.59E-09 |
| 11 | -1.438124 | 5.93E-08 | -7.88E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.82 | mm | 0.198 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a magnification of 26.23 between the display (image side here) and the
  projection surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
