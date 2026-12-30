# Camera viewfinder with two exchangeable front lenses, 0.79x

- lens: US4832470A/table-2
- source: US4832470A
- example: Table 2, embodiment 1, high magnification, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for a small camera with two picture angles. The eyepiece stays; only one small negative
lens is taken out of the light and another one put in at a different place when the camera changes
its focal length. A bright frame is mirrored in from a coated lens surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 15 behind surface 10, as printed in the patent. It is the pupil of the eye.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49108 / 57.57 |  |
| 2 | infinity | 18.2 | air |  |
| 3 | -19.996 | 1.2 | 1.49108 / 57.57 | aspheric |
| 4 | 89.827 | 0.4 | air |  |
| 5 | 40.722 | 1.7 | 1.49108 / 57.57 |  |
| 6 | 833.73 | 9.5 | air |  |
| 7 | infinity | 0.7 | 1.52216 / 58.80 |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 71.618 | 1.8 | 1.49108 / 57.57 |  |
| 10 | -71.618 | 15 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1.65 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.79 |  | 0.0066 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves with -0.92 dioptres (negative: as from an object in front of
  the eye). All four tables of the patent give about -1, so they agree with each other.
- The last thickness is the printed distance EL to the pupil of the eye.
- The conic constant is printed as k = -0.65, which is 1 + K. With K = -1.65 the light of the edge
  of the field leaves with nearly the same convergence as in the middle; with K = -0.65 it changes
  by 1 to 4 dioptres and the picture is bent much more.
- The text says 0.7 for the high magnification in one place, the table 0.79.
- The table was read by an AI from the text of the patent and traced before it was taken.
