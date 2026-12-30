# Camera viewfinder with two exchangeable front lenses, 0.41x

- lens: US4832470A/table-3
- source: US4832470A
- example: Table 3, embodiment 2, low magnification, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for a small camera with two picture angles. The eyepiece stays; only one small negative
lens is taken out of the light and another one put in at a different place when the camera changes
its focal length. A glass block behind it mirrors in a bright frame.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 15 behind surface 8, as printed in the patent. It is the pupil of the eye.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49108 / 57.57 |  |
| 2 | -85 | 3 | air |  |
| 3 | -24.4 | 1.2 | 1.49108 / 57.57 |  |
| 4 | 10.67 | 14.4 | air | aspheric |
| 5 | infinity | 13 | 1.51680 / 64.12 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 20.5 | 2.2 | 1.49108 / 57.57 |  |
| 8 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -1.7 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.41 |  | 0.0066 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves with -1.14 dioptres (negative: as from an object in front of
  the eye). All four tables of the patent give about -1, so they agree with each other.
- The last thickness is the printed distance EL to the pupil of the eye.
- The conic constant is printed as k = -0.7, which is 1 + K. With K = -1.70 the light of the edge of
  the field leaves with nearly the same convergence as in the middle; with K = -0.7 it changes by 1
  to 4 dioptres and the picture is bent much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
