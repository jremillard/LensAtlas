# Aspheric condenser lens of one element, 23.98 mm, NA 0.937

- lens: US5384659A/table-4
- source: US5384659A
- example: Table 4 (embodiment 1, example 4), in text.md
- type: condenser lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.98
- numerical_aperture: 0.937
- wavelength_um: 0.5461
- reading: AI

## Description

A very strong lens of one piece with two aspheric surfaces, by Mitsubishi. It collects the light of
an arc lamp into a parallel beam for a projector. The half angle of the cone is more than 65
degrees. The table runs from the parallel beam to the lamp. The glass has a high index.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 44.9385.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.32801 | 23.25 | 1.81264 / 25.5 | asphere |
| 2 | 1111.37614 | 11.04 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.373162 | 8.84265E-07 | -1.61358E-08 | 8.3256E-12 | -1.02808E-15 |
| 2 | 1987.392541 | 9.64944E-06 | 7.33417E-09 | 7.022E-12 | -2.27056E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.98 | mm | 0.02 | printed | Table 4 |
| bf | back focal length |  | 11.04 | mm | 0.03 | printed | Table 4, the last distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A test of the table: the printed focal length comes out exactly, and the whole wide cone meets
  within about 0.3 mm of the focus.
- The patent also prints WD = 8.11 mm, the free distance to the lamp. It is shorter than the last
  thickness, because the rim of the lens reaches further back than its middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
