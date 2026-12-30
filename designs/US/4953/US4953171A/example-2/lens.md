# Collimator for a laser diode, 10 mm, NA 0.25

- lens: US4953171A/example-2
- source: US4953171A
- example: Example 2, table III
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

A single glass lens that turns the light of a laser diode into a parallel beam, by Ricoh. It is
glued to the cover glass of the laser package, so nothing between them can move. Both faces are
aspheric.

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
| 1 | 6.269 | 2.97309 | 1.57221 | asphere |
| 2 | -54.26998 | 0 | air | asphere |
| 3 | infinity | 0.25 | 1.51118 | cover glass of the laser |
| 4 | infinity | 8.108513 | air |  |

Materials are the index alone.

| surface | K | A4 |
|---|---|---|
| 1 | -0.679826 | -1.799174E-05 |
| 2 | -2.671982 | 3.225297E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | line under the table |
| back_focus | back focus |  | 8.108513 | mm | 0.0324 | printed | line under the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the formula of the text C is called the radius of curvature; it is one over the radius.
- The lens and the cover glass touch with their middle. The printed back focus is counted from the
  cover glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
