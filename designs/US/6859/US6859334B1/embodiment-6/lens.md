# Solid immersion mirror lens for optical discs in one piece of glass, NA 1, flat front face

- lens: US6859334B1/embodiment-6
- source: US6859334B1
- example: 6th embodiment
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 0.5
- wavelength_um: 0.68
- reading: AI

## Description

A tiny lens for optical discs in a single piece of glass. Parallel light enters through the outer
ring of the front face, is reflected by the mirror ring of the rear face and again by the mirror in
the middle of the front face, and meets at the middle of the rear face, still in the glass. The disc
lies very close to this point. By Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 680 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.459.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.12794 | 1.83375 | S1, outer ring |
| 2 | even asphere | -4.51264 | -1.12794 | mirror | S2, outer ring |
| 3 | sphere | infinity | 1.12794 | mirror | S1, middle |
| 4 | sphere | infinity |  |  | image |

Materials are the index at 680 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.3233603E-03 | 2.2793168E-05 | 4.8985589E-05 | -1.9239174E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_glass | focal length on the image side, in the glass |  | 2.256 | mm | 0.005 | printed | embodiment 6 |

## Printed but not compared

- Wavefront error of an eighth of a wave or less, from the text.

## Notes

- The light passes the front face twice: as a refracting face and as a mirror.
- The image lies in the glass, on the rear face.
- The patent prints the numerical aperture 0.545 "in air". It is read here as the radius of the beam
  divided by the printed focal length, so the beam is 2.459 mm wide. Times the index it is 1.00. For
  the second embodiment the text says that the numerical aperture in the glass exceeds 1.
- The patent prints ε = 1 for the aspheres, which is a conic constant K of 0.
- The middle of the beam is lost, because the mirror of the front face covers it. The patent does
  not print its diameter.
- The table was read by an AI from the text of the patent and traced before it was taken.
