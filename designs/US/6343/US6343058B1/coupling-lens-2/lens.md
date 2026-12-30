# Coupling lens for a CD laser at 785 nm, f 11 mm

- lens: US6343058B1/coupling-lens-2
- source: US6343058B1
- example: Example 2 in text.md
- type: collimator lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- wavelength_um: 0.785
- reading: AI

## Description

A small lens by Ricoh that collects the light of a laser diode for an objective lens. It is made so
that coma grows evenly with the field angle. This cancels the coma of the objective when it is
shifted sideways to follow the track.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3. It is not in the text, only for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.79439 | 2 | 1.582 | asphere |
| 2 | -100 | 9.815315 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.48639E-04 | -2.20084E-05 | 9.96038E-06 | -1.97779E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.044 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Written as printed, with the light source on the left. The printed object distance (25 mm for
  examples 1 to 5) says for which distance the coma is balanced; here the object is at infinity, for
  the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
