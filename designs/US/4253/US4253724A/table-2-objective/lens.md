# Collimator for a laser recorder, 3 elements, 17.9 mm, NA 0.26

- lens: US4253724A/table-2-objective
- source: US4253724A
- example: TABLE 2, objective lens, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.9
- numerical_aperture: 0.26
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

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.308.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.316 | 15.01 | 1.79154 |  |
| 2 | -43.789 | 1.18 | air |  |
| 3 | -17.208 | 4.44 | 1.50993 |  |
| 4 | -32.669 | 1.35 | air |  |
| 5 | 16.316 | 10.13 | 1.79154 |  |
| 6 | -489.2 | 11.14176 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.9 | mm | 0.0716 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is turned round here. The patent starts at the laser.
- The table was read by an AI from the text of the patent and traced before it was taken.
