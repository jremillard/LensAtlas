# Viewfinder with an eyepiece that tilts, relay lens, 0.5 times

- lens: US5557458A/embodiment-2
- source: US5557458A
- example: Data 2 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus for a camera held at eye level or at the waist: a relay lens carries the
picture over two mirrors, one of which turns, to an eyepiece that tilts from 0 to 90 degrees. It has
6 elements and shows the scene half as large as the bare eye sees it.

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
| 1 | 35.8865 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | -9.4502 | 9.3926 | air |  |
| 3 | 6.765 | 4.2733 | 1.49241 / 57.66 | element 2 |
| 4 | 20.4194 | 53.9642 | air |  |
| 5 | 38.8016 | 3.9065 | 1.7859 / 44.18 | element 3 |
| 6 | -10.8577 | 1.3109 | 1.84666 / 23.88 | element 4 |
| 7 | -36.4315 | 64.6192 | air | asphere |
| 8 | -27.5324 | 3.0205 | 1.49241 / 57.66 | element 5 |
| 9 | -14.8418 | 10.9056 | air |  |
| 10 | 14.8752 | 1.6234 | 1.60311 / 60.7 | element 6 |
| 11 | 74.1481 | 17.9529 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.7506E-04 | 1.3332E-05 | 4.6573E-08 |
| 7 | 0 | 4.7362E-06 | 1.0638E-08 | 5.2301E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| front | focal length of surfaces 5 to 7 |  | 27.15 | mm | 0.136 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.500; the light reaches the eye with -0.50
  diopters.
- The patent prints only the ratio d_re / f_r = 2.38, the optical path behind the relay lens divided
  by its focal length. From it follows the focal length of the relay lens, 27.15 mm, the expected
  value here.
- The two pictures inside are turned over twice, so the view is upright.
- In the patent P = 1 means a sphere at the bottom of the aspheric surface; the conic constant is P
  - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
