# Binocular telescope with image stabilizer, 8 times, embodiment 2

- lens: US6226123B1/embodiment-2
- source: US6226123B1
- example: Second Embodiment, tables 3 and 4, in text.md
- type: telescope
- elements: 10
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi Kogaku that keeps the picture still when the hand
shakes: the fifth lens moves sideways. The table shows it in the middle. The prisms that turn the
picture upright are listed as plane blocks, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23, the pupil of the eye, diameter 3.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.558 | 5.76 | 1.51633 / 64.1 | element 1 |
| 2 | -53.64 | 2.16 | 1.60342 / 38 | element 2 |
| 3 | -235.853 | 19 | air |  |
| 4 | -271.26 | 3.6 | 1.6968 / 55.5 | element 3 |
| 5 | -54.564 | 2.4 | 1.57135 / 53 | element 4 |
| 6 | 65.5 | 6 | air |  |
| 7 | 50 | 4.2 | 1.49176 / 57.4 | element 5 |
| 8 | -390.413 | 20 | air |  |
| 9 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 10 | infinity | 2 | air |  |
| 11 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 12 | infinity | 5.8 | air |  |
| 13 | -93.62 | 4 | 1.49176 / 57.4 | element 6 |
| 14 | 93.62 | 14.83 | air |  |
| 15 | 23.936 | 6.77 | 1.49176 / 57.4 | element 7 |
| 16 | -10.075 | 0.7 | air |  |
| 17 | -11.19 | 2 | 1.58547 / 29.9 | element 8 |
| 18 | 25.294 | 0.2 | air |  |
| 19 | 24.157 | 6.2 | 1.49176 / 57.4 | element 9 |
| 20 | -15.26 | 0.5 | air |  |
| 21 | 22.703 | 3.5 | 1.60311 / 60.7 | element 10 |
| 22 | -75.123 | 15 | air |  |
| 23 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -8.200000E-07 |
| 14 | 0 | -1.200000E-05 |
| 16 | -1 | -4.600000E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0_f1 | focal length of the objective, surfaces 1 to 8, divided by that of its first lens group, surfaces 1 to 3 |  | 0.83 |  | 0.006 | printed | Table 7, condition (2) |
| d12_f0 | thickness 3 divided by the focal length of surfaces 1 to 8 |  | 0.178 |  | 0.004 | printed | Table 7, condition (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is not printed. The table gives 7.95 times, and the light leaves with -1.0
  dioptre, in all three embodiments. That proves the tables.
- The distance of the eye behind the last lens is not printed; 15 mm is assumed. No other value
  depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
