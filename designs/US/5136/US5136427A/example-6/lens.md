# Eyepiece of a single-lens reflex camera, 2 elements, 65.6 mm

- lens: US5136427A/example-6
- source: US5136427A
- example: Example 6 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Asahi (Pentax), from the patent "Optical system for
use with a viewfinder". A strong positive and a weaker negative plastic lens stand behind the prism.
The short focal length gives a large view of the focusing screen, and aspheric faces keep it sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 81.004 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.472 | 7.237 | 1.49186 / 57.4 | element 1, asphere |
| 2 | -69.886 | 1.944 | air | asphere |
| 3 | 30.528 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | 11.288 | 15 | air |  |
| 5 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 1 | -0.49027 | -8.40087E-08 |
| 2 | -53.6169 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the surfaces 1 to 4 |  | 65.58 | mm | 0.262 | printed | example 6 in text.md |
| finder_magnification | angular magnification of the camera with a 52 mm lens | 52 divided by the focal length | 0.793 |  | 0.003 | printed | example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification of 0.793 is that of the camera with a 52 mm lens: 52 divided by the focal length
  of the eyepiece.
- The distance of 81.004 mm from the focusing screen is the air equivalent of the path through the
  prism. With it the light leaves with -1 dioptre.
- Surface 5 is the place of the eye.
- The table was read by an AI from the text of the patent and traced before it was taken.
