# Binocular telescope with image stabilizer, 10 times, embodiment 3

- lens: US6226123B1/embodiment-3
- source: US6226123B1
- example: Third Embodiment, tables 5 and 6, in text.md
- type: telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi Kogaku that keeps the picture still when the hand
shakes: the third lens moves sideways. The table shows it in the middle. The prisms that turn the
picture upright are listed as plane blocks, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22, the pupil of the eye, diameter 3.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.706 | 3.84 | 1.51602 / 56.8 | element 1 |
| 2 | -35.76 | 1.44 | 1.61293 / 37 | element 2 |
| 3 | -157.235 | 27 | air |  |
| 4 | 300 | 2 | 1.5258 / 56.3 | element 3 |
| 5 | 31.172 | 3 | air |  |
| 6 | 50 | 3 | 1.5258 / 56.3 | element 4 |
| 7 | 313.013 | 17.96 | air |  |
| 8 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 9 | infinity | 4.5 | air |  |
| 10 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 11 | infinity | 5.8 | air |  |
| 12 | -93.62 | 4 | 1.49176 / 57.4 | element 5 |
| 13 | 93.62 | 14.83 | air |  |
| 14 | 23.936 | 6.77 | 1.49176 / 57.4 | element 6 |
| 15 | -10.075 | 0.7 | air |  |
| 16 | -11.19 | 2 | 1.58547 / 29.9 | element 7 |
| 17 | 25.294 | 0.2 | air |  |
| 18 | 24.157 | 6.2 | 1.49176 / 57.4 | element 8 |
| 19 | -15.26 | 0.5 | air |  |
| 20 | 22.703 | 3.5 | 1.60311 / 60.7 | element 9 |
| 21 | -75.123 | 15 | air |  |
| 22 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -1.500000E-06 |
| 6 | 0 | -3.000000E-07 |
| 13 | 0 | -1.200000E-05 |
| 15 | -1 | -4.600000E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f0_f1 | focal length of the objective, surfaces 1 to 7, divided by that of its first lens group, surfaces 1 to 3 |  | 1.53 |  | 0.006 | printed | Table 7, condition (2) |
| d12_f0 | thickness 3 divided by the focal length of surfaces 1 to 7 |  | 0.253 |  | 0.004 | printed | Table 7, condition (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is not printed. The table gives 9.94 times, and the light leaves with -1.0
  dioptre, in all three embodiments. That proves the tables.
- The distance of the eye behind the last lens is not printed; 15 mm is assumed. No other value
  depends on it.
- The Abbe number of surface 6 is printed as 0.0 and taken as 56.3, that of the same plastic
  (index 1.52580) in surface 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
