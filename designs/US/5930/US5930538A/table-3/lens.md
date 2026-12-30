# Relay lens for data printing in a camera, 1.15 times, 2 elements

- lens: US5930538A/table-3
- source: US5930538A
- example: Table 3 in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.9125
- magnification: -1.15
- wavelength_um: 0.5876
- reading: AI

## Description

A small plastic lens by Asahi Kogaku from the patent "Data printing device for camera". It images a
row of light-emitting diodes on the film, 1.15 times as large. It has two lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.001 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.62 | 1.49176 / 57.4 | plate |
| 2 | infinity | 4.87 | air |  |
| 3 | 4.799 | 6.8 | 1.49176 / 57.4 | element 1 |
| 4 | -5.469 | 3.92 | air | asphere |
| 5 | 4.865 | 6.8 | 1.49176 / 57.4 | element 2 |
| 6 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 1 | 1.9E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 3 | mm | 0.02 | printed | Table 3 in text.md |
| magnification | magnification |  | -1.15 |  | 0.004 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the window of the diodes, which lie on surface 1. The object distance of
  0.001 stands for zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
