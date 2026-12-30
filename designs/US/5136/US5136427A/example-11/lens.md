# Eyepiece of a single-lens reflex camera, 2 elements, 65.2 mm

- lens: US5136427A/example-11
- source: US5136427A
- example: Example 11 in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere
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

- Object at a distance of 74.6 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.818 | 8.5 | 1.49186 / 57.4 | element 1, asphere |
| 2 | 63.022 | 0 | air |  |
| 3 | 63.022 | 1.5 | 1.58547 / 29.9 | element 2 |
| 4 | 18 | 15 | air | asphere |
| 5 | infinity | 0 | air | stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.22455 | -5.72694E-06 | -8.00138E-08 |
| 4 | 4.08541 | 0 | -2.04666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_eyepiece | focal length of the surfaces 1 to 4 |  | 65.211 | mm | 0.261 | printed | example 11 in text.md |
| finder_magnification | angular magnification of the camera with a 52 mm lens | 52 divided by the focal length | 0.797 |  | 0.003 | printed | example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification of 0.797 is that of the camera with a 52 mm lens: 52 divided by the focal length
  of the eyepiece.
- The distance of 74.6 mm from the focusing screen is the air equivalent of the path through the
  prism. With it the light leaves with -1 dioptre.
- Surface 5 is the place of the eye.
- Surfaces 2 and 3 touch: the lenses are cemented. The two coefficients of surface 1 are A4 and A6.
- The table was read by an AI from the text of the patent and traced before it was taken.
