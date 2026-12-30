# Ball lens with a plate as laser collimator, NA 0.2

- lens: US4892395A/example-14
- source: US4892395A
- example: Example 14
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

A ball of glass that makes the light of a laser diode parallel, with a flat glass plate between ball
and laser. The parallel light comes first here, so the laser is on the right. From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.8.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.66 | 7.32 | 1.68443 |  |
| 2 | -3.66 | 0.711 | air |  |
| 3 | infinity | 0.2 | 1.51072 | flat plate, the laser touches it |

Materials are the index alone.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.045 | printed | data of the example |
| bf | paraxial focus from the last surface before it |  | 0.200 | mm | 0.01 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed: 0.887 and 0.911 mm for the best place of the laser and the focus near the axis, and 0.13
  waves for the largest wavefront aberration.
- The patent rounds the focal length to 4.5 mm for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
