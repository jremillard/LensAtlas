# Autofocus receiver lens, 1 element, 16.3 mm

- lens: US5534687A/embodiment-1-receiver
- source: US5534687A
- example: Table 1, light receiving system in text.md
- type: single lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.324
- wavelength_um: 0.86
- reading: AI

## Description

A plastic lens that collects infrared light on a position sensitive diode for camera autofocus, by
Nikon Corporation. The first surface is an asphere.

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
| 1 | 8.2925 | 4.5 | 1.48423 | element 1, asphere |
| 2 | -139.04 | 13.43389 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4388 | -4.3029E-05 | -1.1284E-09 | -6.5264E-11 | 7.2888E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the diode; the focus must lie near it |  | 13.8 | mm | 0.4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed distance to the diode is 13.8 mm. The paraxial focus for a far subject lies at 13.43
  mm, for one at 1 m at 13.70 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the aspheric term A4 of surface 1 is -4.3029E-05; the patent prints
  -4.3029E-07. US5496994A prints the same lens with -4.3029E-05. The light spot then shrinks from 39
  to 7 micrometers.
