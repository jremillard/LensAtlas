# Projection television lens, 6 lenses, f = 60.6 mm

- lens: US5404246A/table-4
- source: US5404246A
- example: embodiment 1, example 4 (Table 4), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. The glass
lenses carry most of the power; plastic lenses with aspheric surfaces correct the picture, so warmth
hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 697.17 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.99 | 4 | 1.49425 / 55.4 | asphere |
| 2 | 233.33 | 5.59 | air | asphere |
| 3 | 41.78 | 4.94 | 1.49425 / 55.4 | asphere |
| 4 | 47.33 | 11.52 | air | asphere |
| 5 | 60.05 | 6.27 | 1.51888 / 64.2 |  |
| 6 | 100.92 | 0.5 | air |  |
| 7 | 71.41 | 13.39 | 1.59162 / 61.3 |  |
| 8 | -135.8 | 10.16 | air |  |
| 9 | -228.08 | 5.5 | 1.49425 / 55.4 | asphere |
| 10 | -80.18 | 18.97 | air | asphere |
| 11 | -33.97 | 4 | 1.49425 / 55.4 | asphere |
| 12 | -42.4 | 7 | 1.42609 / 73.2 | cooling liquid |
| 13 | infinity | 11 | 1.5428 / 56.6 | tube glass |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.23428 | -4.06071E-07 | -6.41919E-10 | -4.37813E-15 | 7.18733E-17 |
| 2 | 29.238857 | 9.91811E-07 | -4.12773E-10 | -2.39479E-14 | 7.17838E-17 |
| 3 | -0.737399 | -1.13686E-06 | -7.96438E-10 | 1.35853E-12 | -2.20834E-16 |
| 4 | -2.897055 | -2.85416E-07 | -6.01428E-10 | 1.74794E-12 | -1.06635E-16 |
| 9 | -3.843933 | -1.51145E-06 | 8.10988E-10 | 6.90618E-12 | -1.44482E-15 |
| 10 | -2.263137 | 6.21618E-07 | -9.81828E-10 | 1.01831E-11 | -2.30423E-15 |
| 11 | 0.318385 | -6.91204E-06 | 4.48465E-09 | 1.35042E-12 | -2.52242E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.81 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says only that these lenses have an F-number of 1 or less and a half field of 38
  degrees or more.
- The paraxial image lies 0.62 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
