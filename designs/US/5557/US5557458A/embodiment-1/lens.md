# Viewfinder with an eyepiece that tilts, relay lens, 0.5 times

- lens: US5557458A/embodiment-1
- source: US5557458A
- example: Data 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a camera held at eye level or at the waist: a relay lens carries the
picture over two mirrors, one of which turns, to an eyepiece that tilts from 0 to 90 degrees. It has
7 elements and shows the scene half as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.6259 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -8.9357 | 9.4936 | air |  |
| 3 | 11.704 | 4.3064 | 1.49241 / 57.66 | element 2 |
| 4 | -43.642 | 46.0018 | air |  |
| 5 | -79.1357 | 3.0129 | 1.49241 / 57.66 | element 3, asphere |
| 6 | -59.7476 | 1.0152 | air |  |
| 7 | 38.8013 | 4.1963 | 1.7859 / 44.18 | element 4 |
| 8 | -10.8582 | 1.3597 | 1.84666 / 23.88 | element 5 |
| 9 | -35.6486 | 63.6451 | air |  |
| 10 | -39.8188 | 2.9995 | 1.49241 / 57.66 | element 6 |
| 11 | -14.4644 | 10.7364 | air |  |
| 12 | 16.436 | 4.3186 | 1.49241 / 57.66 | element 7 |
| 13 | 101.641 | 19.4237 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.9678E-04 | -2.0454E-05 | 1.7041E-06 |
| 5 | 0 | 1.3818E-06 | -1.2111E-06 | 2.2331E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front | focal length of surfaces 5 to 9 |  | 25.26 | mm | 0.126 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.500; the light reaches the eye with -0.50
  diopters.
- The patent prints only the ratio d_re / f_r = 2.52, the optical path behind the relay lens divided
  by its focal length. From it follows the focal length of the relay lens, 25.26 mm, the expected
  value here.
- The two pictures inside are turned over twice, so the view is upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
