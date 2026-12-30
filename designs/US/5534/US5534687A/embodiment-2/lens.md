# Autofocus lens for lamp and receiver, 1 element, 15.5 mm

- lens: US5534687A/embodiment-2
- source: US5534687A
- example: Table 2, light receiving system in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.505
- wavelength_um: 0.86
- reading: AI

## Description

A plastic lens that collects infrared light on a position sensitive diode for camera autofocus, by
Nikon Corporation. The first surface is an asphere. The lens of the lamp is the same one turned
round.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent gives the index for the infrared light of the lamp, but not the wavelength in the
  table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant k as 1 for a sphere. K here is k - 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5922 | 4 | 1.48423 | element 1, asphere |
| 2 | -559.9 | 12.83973 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3338 | -7.8781E-05 | -5.2652E-09 | -1.3717E-11 | -2.4369E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the diode; the focus must lie near it |  | 12.9 | mm | 0.1 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens of the lamp has an outer diameter of 13 mm.
- The printed distance to the diode is 12.9 mm. The paraxial focus for a far subject lies at 12.84
  mm, for one at 4 m at 12.90 mm.
- The table prints the light projecting lens too. It has the same numbers in the other direction, so
  it has no file of its own.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the aspheric term A4 of surface 1 is -7.8781E-05; the patent prints
  -7.8781E-07. US5496994A prints the same lens with -7.8781E-05. The light spot then shrinks from 58
  to 10 micrometers.
