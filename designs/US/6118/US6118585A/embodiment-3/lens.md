# Binocular telescope with a lens that steadies the picture

- lens: US6118585A/embodiment-3
- source: US6118585A
- example: Embodiment 3, Tables 5 and 6, in text.md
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
| 1 | 32.417 | 4.8 | 1.51633 / 64.1 |  |
| 2 | -103.351 | 7 | air |  |
| 3 | -65.705 | 1.8 | 1.73520 / 41.1 |  |
| 4 | 37.143 | 3 | air |  |
| 5 | 45.151 | 4 | 1.49176 / 57.4 | asphere |
| 6 | -84.074 | 25.658 | air |  |
| 7 | infinity | 34 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 8 | infinity | 4.5 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | erecting prism, drawn straight |
| 10 | infinity | 18.729 | air |  |
| 11 | 64.332 | 1.5 | 1.80518 / 25.4 |  |
| 12 | 13.062 | 8.5 | 1.60311 / 60.7 |  |
| 13 | -16.703 | 0.5 | air |  |
| 14 | 18.961 | 4.5 | 1.69680 / 55.5 |  |
| 15 | -110.195 | 12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 5 | 0 | -2.5086E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 6 |  | 106.688 | mm | 0.43 | printed | Table 8, f_0 |
| fl_1 | focal length of lens 1, surfaces 1 to 2 |  | 48.375 | mm | 0.37 | printed | Table 8 |
| fl_2 | focal length of lens 2, surfaces 3 to 4 |  | -32.038 | mm | 0.25 | printed | Table 8 |
| fl_3 | focal length of lens 3, surfaces 5 to 6 |  | 60.351 | mm | 0.5 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The eyepiece has the focal length 13.36 mm and the telescope enlarges 8.07 times. Both are
  calculated and not printed.
- The last thickness is a choice; the patent prints none.
- The light leaves with -1.02 dioptres in all three examples, the usual setting of an eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
