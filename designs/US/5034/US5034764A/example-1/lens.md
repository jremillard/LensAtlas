# Zoom objective of a camera finder with eye-level and waist-level view, 3 elements

- lens: US5034764A/example-1
- source: US5034764A
- example: Numerical data example, objective (surfaces 1 to 8)
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a camera finder. Its picture lies on the front face of the prism behind it and is
seen through an eyepiece at the back or, over two curved mirrors, from above. The table holds the
objective with its glass plate only. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | d2 | d4 | d6 |
|---|---|---|---|
| 1 | 8.797 | 1.8 | 9.589 |
| 2 | 0.8 | 18.886 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.1382 | 1.5122 | 1.58362 / 30.37 |  |
| 2 | 14.5552 | d2 | air |  |
| 3 | 12.7909 | 4.3 | 1.49216 / 57.50 | asphere |
| 4 | -17.896 | d4 | air |  |
| 5 | -20.0266 | 2.5 | 1.49216 / 57.50 | asphere |
| 6 | -8.134 | d6 | air |  |
| 7 | infinity | 1 | 1.52330 |  |
| 8 | infinity | 0.85 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -14.8726 | 6.9202E-04 | -1.7258E-05 | 2.6969E-07 | -8.1735E-10 |
| 5 | 0 | -2.0797E-04 | 2.677E-05 | -8.2695E-07 | -1.1928E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the first picture | position 1, wide angle | 0.85 | mm | 0.3 | printed | d_8, text (20) |
| image_2 | distance from the last surface to the first picture | position 2, tele | 0.85 | mm | 0.3 | printed | d_8, text (20) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Left out: the prism with two aspheric mirrors that form a second picture (surfaces 9 to 12). They
  stand at 22.5 and 45 degrees to the light, and the text does not say in which direction the second
  one turns it. All values are in [text.md](../text.md).
- The table prints the Abbe number of the glass plate as 0.00, so only its index is given.
- The table was read by an AI from the text of the patent and traced before it was taken.
