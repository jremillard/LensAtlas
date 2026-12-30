# Projection lens for a microparticle device, 5 elements, 17.2 mm

- lens: US9134513B2/example-3
- source: US9134513B2
- example: Example 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 17.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a microparticle device by ITRI from the patent "Projection lens, projection
device and optically-induced microparticle device". It has 5 elements with 4 aspheric surfaces. The
focal length is 17.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1 from surface 1.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air |  |
| 2 | -8.62136 | 7.003081 | 1.72 / 38.0 | asphere |
| 3 | -20.4833 | 0.492507 | air | asphere |
| 4 | 11.67706 | 6.999496 | 1.73 / 54.7 |  |
| 5 | 233.4015 | 2.1894 | air |  |
| 6 | infinity | 2.706467 | air | stop |
| 7 | -8.19784 | 2.146288 | 1.78 / 25.7 |  |
| 8 | 59.29547 | 5.736609 | 1.68 / 54.9 |  |
| 9 | -17.3499 | 0.1 | air |  |
| 10 | 24.58653 | 6.368737 | 1.53 / 56 | asphere |
| 11 | -16.1125 | 102.0622 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 5.04275 | 0 | 0 |
| 3 | -12.90792 | 0 | 0 |
| 10 | -5.70823 | 6.02E-07 | -2.59E-09 |
| 11 | -1.438124 | 5.93E-08 | -7.88E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.2 | mm | 0.172 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Third state: the front lenses are exchanged for a lens group with a focal length of 22.38 and the
  picture is made smaller.
- The patent prints a magnification of 0.2 and a distance of 1 to the projection surface. With them
  the display lies 102.06 behind the last lens (calculated). The table prints 19.86221, the value of
  table 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
