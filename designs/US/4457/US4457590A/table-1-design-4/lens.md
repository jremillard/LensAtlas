# Gradient-index video disc lens, 8.87 mm thick

- lens: US4457590A/table-1-design-4
- source: US4457590A
- example: Table 1, line 4
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 8.0
- numerical_aperture: 0.45
- wavelength_um: 0.6328
- reading: AI

## Description

A single lens for reading video discs, made of gradient glass with two spherical surfaces. The index
falls with the distance from the axis. The patent compares 29 such lenses that differ in how strong
the gradient is; the last lines of each table come closest to a perfect point. From Corning.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index: the patent does not name the wavelength.
- The patent prints the curvatures; the radii here are 1 / curvature.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.2.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.346297 | 8.87 | gradient |  |
| 2 | -39.54132 | 3.373742 | air |  |

Materials are gradient glass, in the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.6328 | 1.5 | -3.98E-03 | -1.1115E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.4 | printed | text: about 8 mm for all lenses |

## Printed but not compared

- Third-order astigmatism -1.09 µm, field curvature -2.4 µm and radius of the spot on the axis 0.79
  µm: printed, not recalculated.

## Notes

- The wavelength is not printed. 0.6328 um, the laser of the first video disc players, is assumed
  for the drawings.
- A cover layer on the disc is not mentioned and not part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
