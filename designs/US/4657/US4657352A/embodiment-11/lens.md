# Lens for an optical disc or a laser diode, one aspheric element with a flat back, f = 13 mm, NA 0.1673

- lens: US4657352A/embodiment-11
- source: US4657352A
- example: Embodiment 11
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.1673
- wavelength_um: 0.83
- reading: AI

## Description

A single lens by Canon with one aspheric front and a flat back, for parallel laser light, without a
cover plate.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.35.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.63859 | 7.8 | 1.74143 | asphere |
| 2 | infinity | 8.521 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.97634E-05 | -7.13419E-07 | -5.11056E-09 | -9.67598E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.052 | printed | table |
| bf | distance from the last surface to the focus |  | 8.521 | mm | 0.0341 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focus lies in air.
- The numerical aperture is on the side of the focus. The entrance pupil diameter is twice the focal
  length times it.
- The odd terms are called A' to D' in the patent, the even ones B to E.
- C_1 (A6) is printed as -1.12086 x 10^-7. These digits belong to embodiment 10. The lens is
  otherwise a copy of embodiment 6, and with its value -7.13419 x 10^-7 the error on the axis falls
  from 0.6 to 0.005 um, so this value is used.
- The table gives no plate thickness. With no plate the printed distance to the focus fits exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
