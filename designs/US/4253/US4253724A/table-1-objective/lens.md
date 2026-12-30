# Collimator for a laser recorder, 4 elements, 10 mm, NA 0.47

- lens: US4253724A/table-1-objective
- source: US4253724A
- example: TABLE 1, objective lens, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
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

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.684 | 4.21 | 1.50993 |  |
| 2 | -174.442 | 54.4 | air |  |
| 3 | 60.154 | 8.42 | 1.79154 |  |
| 4 | -34.884 | 3.75 | air |  |
| 5 | -16.316 | 5.37 | 1.50993 |  |
| 6 | -36.505 | 1.94 | air |  |
| 7 | 12.905 | 4.46 | 1.79154 |  |
| 8 | 73.011 | 11.95614 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is turned round here. The patent starts at the laser.
- The table was read by an AI from the text of the patent and traced before it was taken.
