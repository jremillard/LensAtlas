# Correcting lens for the eyepiece side of a surgical laser microscope

- lens: US4669839A/table-ii
- source: US4669839A
- example: Table II, in text.md
- type: adapter lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A cemented pair by Zeiss without any power. It stands behind the main lens of table-i in the viewing
path only and takes away the color error that the main lens has in visible light, because it is made
for the laser at 1064 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -137.25 | 7 | 1.8052 / 25.4 |  |
| 2 | -91.07 | 7 | 1.6177 / 49.8 |  |
| 3 | -170.31 | 20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | power of the lens, one over the focal length |  | 0 | 1/mm | 2e-05 | printed | Table II, both distances infinite |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is a choice; the light is parallel there.
- The table was read by an AI from the text of the patent and traced before it was taken.
