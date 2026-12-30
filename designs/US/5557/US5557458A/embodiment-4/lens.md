# Viewfinder with an eyepiece that tilts, relay lens, 0.5 times

- lens: US5557458A/embodiment-4
- source: US5557458A
- example: Data 4 in text.md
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
| 1 | 27.4016 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -8.8134 | 9.5036 | air |  |
| 3 | 10.2843 | 4.3108 | 1.49241 / 57.66 | element 2 |
| 4 | -78.9221 | 49.3125 | air |  |
| 5 | 38.7422 | 2 | 1.7859 / 44.18 | element 3 |
| 6 | -10.7392 | 1.4053 | 1.84666 / 23.88 | element 4 |
| 7 | -35.6242 | 0.9979 | air |  |
| 8 | 59.4039 | 2.9994 | 1.49241 / 57.66 | element 5, asphere |
| 9 | 79.8355 | 60.3531 | air |  |
| 10 | -43.6899 | 2.999 | 1.49241 / 57.66 | element 6 |
| 11 | -14.2844 | 10.7257 | air |  |
| 12 | 16.8927 | 5.5407 | 1.49241 / 57.66 | element 7 |
| 13 | 101.2573 | 21.5828 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.5448E-04 | -2.0522E-07 | 2.5029E-07 |
| 8 | 0 | -7.2723E-06 | -1.0732E-06 | 4.0039E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front | focal length of surfaces 5 to 9 |  | 24.94 | mm | 0.125 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.500; the light reaches the eye with -0.50
  diopters.
- The patent prints only the ratio d_re / f_r = 2.42, the optical path behind the relay lens divided
  by its focal length. From it follows the focal length of the relay lens, 24.94 mm, the expected
  value here.
- The two pictures inside are turned over twice, so the view is upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
