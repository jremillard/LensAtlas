# Binocular telescope with a lens that steadies the picture

- lens: US6118585A/embodiment-2
- source: US6118585A
- example: Embodiment 2, Tables 3 and 4, in text.md
- type: afocal telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi Kogaku (Pentax). The third lens of the objective moves
sideways and cancels the shaking of the hands. Two prisms turn the picture upright; they are drawn
as straight blocks of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.748 | 4.8 | 1.51633 / 64.1 |  |
| 2 | -170.464 | 16 | air |  |
| 3 | -34.268 | 1.8 | 1.71736 / 29.5 |  |
| 4 | 91.112 | 4 | air |  |
| 5 | 75.895 | 3 | 1.52538 / 56.3 | asphere |
| 6 | -110.419 | 3.043 | air |  |
| 7 | infinity | 34 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 8 | infinity | 4.5 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 10 | infinity | 19.835 | air |  |
| 11 | 76.731 | 1.5 | 1.80518 / 25.4 |  |
| 12 | 11.182 | 8.5 | 1.58913 / 61.2 |  |
| 13 | -17.419 | 0.5 | air |  |
| 14 | 14.754 | 4.5 | 1.69680 / 55.5 |  |
| 15 | -3952.463 | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -1.5639E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 6 |  | 106.689 | mm | 0.43 | printed | Table 8, f_0 |
| fl_1 | focal length of lens 1, surfaces 1 to 2 |  | 49.458 | mm | 0.37 | printed | Table 8 |
| fl_2 | focal length of lens 2, surfaces 3 to 4 |  | -34.506 | mm | 0.25 | printed | Table 8 |
| fl_3 | focal length of lens 3, surfaces 5 to 6 |  | 86.09 | mm | 0.5 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eyepiece has the focal length 13.34 mm and the telescope enlarges 8.09 times. Both are
  calculated and not printed.
- The last thickness is a choice; the patent prints none.
- The light leaves with -1.00 dioptres in all three examples, the usual setting of an eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
