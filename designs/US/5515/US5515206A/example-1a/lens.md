# Four-sided camera lens, wide-angle side, 25 mm

- lens: US5515206A/example-1a
- source: US5515206A
- example: Example 1a in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens by Peng; Gentle from the patent "Multi-facet lens component". It has 1 elements and 1
aspheric surface. The focal length is 25 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.70334 | 17 | 1.487927 / 70.2957 | element 1, asphere |
| 2 | -19.34203 | 19.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.05651E-04 | 8.18962E-07 | -1.0716E-08 | 4.08826E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | Example 1a in text.md |
| bf | paraxial focus from the last surface |  | 19.11 | mm | 0.1 | printed | Example 1a in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One piece of plastic or glass has four curved sides. Turned by 90 degrees on its axis it is
  another lens. The table numbers the aspheric terms 1 and 2; the text says that they belong to S1
  and S3, and with that both lenses are sharp.
- These are the sides S1 and S2.
- The table was read by an AI from the text of the patent and traced before it was taken.
