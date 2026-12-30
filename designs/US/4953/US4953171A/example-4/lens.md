# Collimator for a laser diode, 10 mm, NA 0.25

- lens: US4953171A/example-4
- source: US4953171A
- example: Example 4, table VII
- type: optical disc lens or collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.25
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens that turns the light of a laser diode into a parallel beam, by Ricoh. It closes
the laser package itself, in the place of the cover glass. One face is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8874 | 1.5 | 1.7661 | asphere |
| 2 | 61.8059 | 9.0553 | air |  |

Materials are the index alone.

| surface | K | A4 |
|---|---|---|
| 1 | -0.5448 | 1.5864E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | line under the table |
| back_focus | back focus |  | 9.0553 | mm | 0.0362 | printed | line under the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the formula of the text C is called the radius of curvature; it is one over the radius.
- The table was read by an AI from the text of the patent and traced before it was taken.
