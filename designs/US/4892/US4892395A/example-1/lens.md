# Ball lens as laser collimator, NA 0.2

- lens: US4892395A/example-1
- source: US4892395A
- example: Example 1
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.2
- wavelength_um: 0.78
- reading: AI

## Description

A ball of glass that makes the light of a laser diode parallel. A ball needs no alignment and is
cheap; with a high index its errors stay small enough. The parallel light comes first here, so the
laser is on the right. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.8.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.793 | 5.586 | 1.45 |  |
| 2 | -2.793 | 1.706833 | air |  |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.045 | printed | data of the example |
| bf | paraxial focus from the last surface |  | 1.707 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed: the best place of the laser is 1.646 mm from the ball, the largest wavefront aberration
  there is 0.35 waves. The focus near the axis is 1.707 mm from the ball.
- The patent rounds the focal length to 4.5 mm for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
