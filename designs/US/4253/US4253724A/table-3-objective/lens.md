# Collimator for a laser recorder, 1 element, 10 mm, NA 0.47

- lens: US4253724A/table-3-objective
- source: US4253724A
- example: TABLE 3, objective lens, in text.md
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A lens for a laser printer, by Canon. It makes the light of a small semiconductor laser parallel
before a turning mirror and a scanning lens send it over the drum. The table runs backwards here:
parallel light comes in and is focused on the laser.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.833 | 5.32 | 1.78331 | asphere |
| 2 | infinity | 7.016656 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.44747E-04 | -3.52553E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is turned round here. The patent starts at the laser.
- The table was read by an AI from the text of the patent and traced before it was taken.
