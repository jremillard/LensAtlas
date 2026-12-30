# Zoom lens, 4 elements, 7.493 to 12.488 mm

- lens: US7145731B2/embodiment-1
- source: US7145731B2
- example: Embodiment 1, tables 1 and 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.493 to 12.488
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 7.493 to 12.488 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d3 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 7.493 | 0.1 | 2.7 | 2.26 | 0.75 |
| 2 | 12.488 | 2.91 | 7.04 | 0.75 | 0.75 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.176 | 1.94 | 1.517 / 64.2 | element 1 |
| 2 | -5.919 | 0.59 | 1.62 / 36.4 | element 2 |
| 3 | -39.92 | d3 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | 6.244 | 2.02 | 1.53 / 55.9 | element 3, asphere |
| 6 | -6.387 | d6 | air | asphere |
| 7 | -4.193 | 1 | 1.847 / 23.8 | element 4 |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 2.604 | 1.677E-03 | 3.02E-04 | 4.8E-05 | -3E-06 |
| 6 | -4.974 | 2.898E-03 | 5.91E-04 | 9.3E-05 | -5E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.75 | mm | 0.1 | printed | Embodiment 1, tables 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.75 | mm | 0.1 | printed | Embodiment 1, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal lengths of the whole lens; the text speaks of a zoom ratio of about 2,
  the table gives 1.67.
- The table was read by an AI from the text of the patent and traced before it was taken.
