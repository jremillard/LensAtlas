# Disc lens with one aspheric surface, NA 0.45

- lens: US4820029A/example-7
- source: US4820029A
- example: Example 7
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- numerical_aperture: 0.45
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens for optical disc players. Only its first surface is aspheric; the second is
flat, which makes the mold cheaper. The high index of the glass makes the lens less sensitive to
small errors of position. From Alps Electric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.005.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.56 | 2.8 | 1.8 | asphere |
| 2 | infinity | 2.12 | air | working distance |
| 3 | infinity | 1.2 | 1.55 | disc, not printed |

Materials are the index alone.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.531 | -4E-06 | -1.38E-05 | -1.51E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the disc. A plate of 1.2 mm with the index 1.55, the usual disc cover,
  is added: with it the light comes to a sharp focus at its far side in all ten examples.
- Numerical aperture: the text says that a numerical aperture of 0.45 suits a focal length of 4.45
  mm. It is not printed with the examples.
- The patent prints r1 = 358. The point is lost, and the last digit is wrong too: the printed focal
  length 4.45 with a flat second surface needs exactly 3.56 (3.58 would give 4.475).
- The table was read by an AI from the text of the patent and traced before it was taken.
