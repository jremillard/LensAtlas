# Front teleconverter, 1.5 times, 4 elements

- lens: US7136226B2/example-2
- source: US7136226B2
- example: Example 2, table 3 in text.md
- type: front teleconverter
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A front teleconverter by Nikon Corporation from the patent "Front teleconverter lens system". It is
put in front of a camera lens and makes its focal length 1.5 times as long. It has 4 elements and
one diffractive surface that corrects the color.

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
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.68718 | 2.5 | 1.7847 / 26.3 | element 1 |
| 2 | 49.99323 | 12.3 | 1.53996 / 59.47 | element 2 |
| 3 | -374.65414 | 0 | 10001 / -3.453 | diffractive layer, asphere |
| 4 | -374.65414 | 33.3 | air |  |
| 5 | -115.96368 | 4 | 1.80518 / 25.43 | element 3 |
| 6 | -53.52406 | 2 | 1.734 / 51.47 | element 4 |
| 7 | 117.34088 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 |
|---|---|---|
| 3 | 0 | 2.7743E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification of the front teleconverter | surfaces 1 to 7, small angles | 1.515 |  | 0.005 | printed | text.md, Afocal Magnification M |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is written the way of the patent: as a zero-thickness layer of index 10001
  at the d line (ultra-high index method), one face of which is an asphere with a tiny difference in
  shape.
- The Abbe numbers are calculated from the printed indices at the d, C and F lines.
- The patent uses it in front of an imaging lens that this table does not repeat.
- The table was read by an AI from the text of the patent and traced before it was taken.
