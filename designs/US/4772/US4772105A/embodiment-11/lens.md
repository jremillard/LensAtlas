# Gradient-index disc lens with two aspheric surfaces, NA 0.53

- lens: US4772105A/embodiment-11
- source: US4772105A
- example: Embodiment 11
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- numerical_aperture: 0.53
- wavelength_um: 0.8
- reading: AI

## Description

A lens for optical disc players in one piece of gradient glass. Both surfaces are aspheric as well,
which leaves enough room between lens and disc and keeps the image sharp off the axis. The light
goes through the disc, which is part of the table. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 800 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints P = 1 + K; the table here has K.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.06.
- Field: image heights up to 0.0245.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.901 | 1.425 | gradient | asphere |
| 2 | -1.529 | 0.441 | air | working distance, asphere |
| 3 | infinity | 0.2943 | 1.58 | disc |

Materials are gradient glass (the table below) and the index alone.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 55.1512 | -2.261E-01 | -1.8002E-01 | -4.0507E-01 |
| 2 | -5.2631 | -2.2154E-01 | 1.8119E-01 | 0 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.8 | 1.65 | -2.6535E-01 | -4.705E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are scaled so that the focal length is 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
