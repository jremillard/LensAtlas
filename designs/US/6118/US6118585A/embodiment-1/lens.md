# Binocular telescope with a lens that steadies the picture

- lens: US6118585A/embodiment-1
- source: US6118585A
- example: Embodiment 1, Tables 1 and 2, in text.md
- type: afocal telescope
- elements: 10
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
| 1 | 30 | 4.8 | 1.51633 / 64.1 |  |
| 2 | -111.871 | 12 | air |  |
| 3 | -37.7 | 1.8 | 1.64769 / 33.8 |  |
| 4 | 44.77 | 4 | air |  |
| 5 | 60 | 3 | 1.52580 / 56.3 | asphere |
| 6 | -101.037 | 6.57 | air |  |
| 7 | infinity | 34 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 8 | infinity | 4.5 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 10 | infinity | 5.8 | air |  |
| 11 | -93.62 | 4 | 1.49176 / 57.4 |  |
| 12 | 93.62 | 14.83 | air | asphere |
| 13 | 23.936 | 6.77 | 1.49176 / 57.4 |  |
| 14 | -10.075 | 0.7 | air | asphere |
| 15 | -11.19 | 2 | 1.58547 / 29.9 |  |
| 16 | 25.294 | 0.2 | air |  |
| 17 | 24.157 | 6.2 | 1.49176 / 57.4 |  |
| 18 | -15.26 | 0.5 | air |  |
| 19 | 22.703 | 3.5 | 1.60311 / 60.7 |  |
| 20 | -75.123 | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -1.4E-06 |
| 12 | 0 | -1.2E-05 |
| 14 | -1 | -4.6E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 6 |  | 106.605 | mm | 0.43 | printed | Table 8, f_0 |
| fl_1 | focal length of lens 1, surfaces 1 to 2 |  | 46.35 | mm | 0.37 | printed | Table 8 |
| fl_2 | focal length of lens 2, surfaces 3 to 4 |  | -31.33 | mm | 0.25 | printed | Table 8 |
| fl_3 | focal length of lens 3, surfaces 5 to 6 |  | 72.058 | mm | 0.5 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eyepiece has the focal length 13.36 mm and the telescope enlarges 8.07 times. Both are
  calculated and not printed.
- The last thickness is a choice; the patent prints none.
- The light leaves with -1.01 dioptres in all three examples, the usual setting of an eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
