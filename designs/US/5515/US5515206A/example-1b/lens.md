# Four-sided camera lens, telephoto side, 70 mm

- lens: US5515206A/example-1b
- source: US5515206A
- example: Example 1b in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 69.98
- wavelength_um: 0.5876
- reading: AI

## Description

A single lens by Peng; Gentle from the patent "Multi-facet lens component". It has 1 elements and 1
aspheric surface. The focal length is 69.98 mm.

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
| 1 | -38.56876 | 17 | 1.487927 / 70.2957 | element 1, asphere |
| 2 | -20.77254 | 80.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.0455E-05 | 7.87311E-08 | 6.27248E-09 | -1.69571E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 69.98 | mm | 0.32 | printed | Example 1b in text.md |
| bf | paraxial focus from the last surface |  | 80.12 | mm | 0.4 | printed | Example 1b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One piece of plastic or glass has four curved sides. Turned by 90 degrees on its axis it is
  another lens. The table numbers the aspheric terms 1 and 2; the text says that they belong to S1
  and S3, and with that both lenses are sharp.
- These are the sides S3 and S4; both are printed with a minus sign, so side S3 is hollow.
- The table was read by an AI from the text of the patent and traced before it was taken.
