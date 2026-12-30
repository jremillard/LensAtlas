# Coupling lens for a CD laser at 785 nm, f 11 mm

- lens: US6343058B1/comparison-lens-1
- source: US6343058B1
- example: First comparison lens in text.md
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

A small lens by Ricoh that collects the light of a laser diode for an objective lens. It is one of
two lenses that the patent uses for comparison: free of errors alone, but not together with a
shifted objective.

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
| 1 | 5.28659 | 2 | 1.582 | asphere |
| 2 | 24.9828 | 9.560849 | air | asphere |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.17154E-05 | -2.44439E-06 | -3.94763E-05 | 1.83678E-05 |
| 2 | 21.536618 | 4.11875E-04 | 2.91287E-05 | -2.59571E-04 | 1.713E-04 |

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
