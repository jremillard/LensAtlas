# Projection television lens, 6 lenses, f = 61.5 mm

- lens: US5404246A/table-2
- source: US5404246A
- example: embodiment 1, example 2 (Table 2), in text.md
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

- Object at a distance of 690.13 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.52 | 5 | 1.49174 / 55.4 | asphere |
| 2 | 236.52 | 10.25 | air | asphere |
| 3 | 58.02 | 4.65 | 1.49174 / 55.4 | asphere |
| 4 | 56.85 | 8.47 | air | asphere |
| 5 | 57.24 | 9.78 | 1.59161 / 61.3 |  |
| 6 | 155.23 | 2.2 | air |  |
| 7 | 75.52 | 12.64 | 1.59161 / 61.3 |  |
| 8 | -185.51 | 10.34 | air |  |
| 9 | -124.15 | 4.6 | 1.48919 / 55.4 | asphere |
| 10 | -72.89 | 21.93 | air | asphere |
| 11 | -36.4 | 4 | 1.50083 / 53.5 | asphere |
| 12 | -40.12 | 5 | 1.4208 / 73.2 | cooling liquid |
| 13 | infinity | 11 | 1.5658 / 55.2 | tube glass |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -10.956528 | -6.22907E-07 | -5.41402E-10 | 8.33478E-14 | 3.61057E-17 |
| 2 | 29.525764 | 9.28301E-07 | -2.16383E-10 | -2.27761E-13 | 1.19642E-16 |
| 3 | -0.119726 | 3.41349E-07 | -2.27551E-10 | 1.06886E-12 | -2.87335E-16 |
| 4 | -2.336683 | 1.48006E-08 | 2.10561E-11 | 1.72013E-12 | -4.09047E-16 |
| 9 | 6.795873 | -3.32019E-06 | 2.5449E-09 | 1.16599E-11 | -8.21512E-15 |
| 10 | 0.195697 | -6.62184E-08 | -5.92867E-11 | 1.69306E-11 | -1.04531E-14 |
| 11 | 0.413122 | -5.29726E-06 | 1.35301E-09 | 3.94506E-12 | -2.4271E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.53 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says only that these lenses have an F-number of 1 or less and a half field of 38
  degrees or more.
- The paraxial image lies 0.41 mm behind the phosphor. Rays further out meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
