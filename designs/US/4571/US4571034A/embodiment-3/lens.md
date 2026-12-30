# Disc lens with two aspheric surfaces, NA 0.47

- lens: US4571034A/embodiment-3
- source: US4571034A
- example: Embodiment 3
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- numerical_aperture: 0.47
- wavelength_um: 0.8
- reading: AI

## Description

A single lens for optical disc players and recorders with two aspheric surfaces and a high index.
The light goes through the disc, which is part of the table. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.94.
- Field: image heights up to 0.0217.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7187 | 0.3261 | 1.74289 | asphere |
| 2 | 17.7675 | 0.631 | air | working distance, asphere |
| 3 | infinity | 0.2609 | 1.48821 | disc |

Materials are the index alone.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.2877 | 2.9521E-01 | 8.997E-02 |
| 2 | 0.0995 | 9.117E-02 | -1.0922E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are scaled so that the focal length is 1.
- The table prints r_1 twice. The second one is r_2.
- The table was read by an AI from the text of the patent and traced before it was taken.
