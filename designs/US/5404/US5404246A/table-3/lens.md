# Projection television lens, 6 lenses, f = 60.7 mm

- lens: US5404246A/table-3
- source: US5404246A
- example: embodiment 1, example 3 (Table 3), in text.md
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
| 1 | 149.45 | 4 | 1.49174 / 55.4 | asphere |
| 2 | 252.24 | 6.26 | air | asphere |
| 3 | 41.38 | 4.8 | 1.49174 / 55.4 | asphere |
| 4 | 46.36 | 10.89 | air | asphere |
| 5 | 60.08 | 6.28 | 1.51888 / 64.2 |  |
| 6 | 100.91 | 0.5 | air |  |
| 7 | 71.4 | 13.49 | 1.59162 / 61.3 |  |
| 8 | -136.2 | 10.2 | air |  |
| 9 | -188.33 | 4.91 | 1.48919 / 55.4 | asphere |
| 10 | -75.63 | 19.49 | air | asphere |
| 11 | -33.98 | 4 | 1.48616 / 55.4 | asphere |
| 12 | -42.52 | 7 | 1.4208 / 73.2 | cooling liquid |
| 13 | infinity | 11 | 1.5658 / 55.2 | tube glass |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.658822 | -5.45389E-07 | -6.19467E-10 | 7.88221E-14 | 4.57781E-17 |
| 2 | 33.847817 | 7.33093E-07 | -2.74917E-10 | -7.04158E-14 | 1.01928E-16 |
| 3 | -0.693181 | -1.11062E-06 | -5.69435E-10 | 1.29346E-12 | -2.9504E-16 |
| 4 | -2.545453 | -3.59103E-07 | -4.10195E-10 | 1.886E-12 | -2.72767E-16 |
| 9 | 5.393079 | -1.52649E-06 | -9.44574E-10 | 1.01603E-11 | -2.06334E-15 |
| 10 | -1.268523 | 4.11058E-07 | -1.4873E-09 | 1.09447E-11 | -1.39822E-15 |
| 11 | 0.315579 | -7.47705E-06 | 3.67236E-09 | 4.31275E-12 | -5.38622E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.76 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says only that these lenses have an F-number of 1 or less and a half field of 38
  degrees or more.
- The paraxial image lies 0.58 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
