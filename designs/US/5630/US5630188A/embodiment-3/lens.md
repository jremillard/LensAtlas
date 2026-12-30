# Bright-frame viewfinder, 0.431 times

- lens: US5630188A/embodiment-3
- source: US5630188A
- example: EMBODIMENT 3 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Ricoh with a bright frame that is mirrored into the view. Two weak negative lenses
and an eyepiece, all of plastic, show the scene 0.431 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.508 | 1 | 1.49154 / 57.82 | element 1, asphere |
| 2 | 13.669 | 3.7 | air |  |
| 3 | -13.684 | 1 | 1.49154 / 57.82 | element 2, asphere |
| 4 | -144.274 | 0.1 | air |  |
| 5 | infinity | 12 | 1.49154 / 57.82 | plate or prism, drawn straight |
| 6 | infinity | 0.1 | air |  |
| 7 | 17.6 | 3.1 | 1.49154 / 57.82 | element 3, asphere |
| 8 | -27.09 | 13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -28.94084 | 2.27232E-04 | 2.31739E-07 | -1.81414E-08 | 4.37716E-10 |
| 3 | 0.75282 | -6.54192E-04 | 6.80773E-06 | -1.35843E-07 | 1.53849E-09 |
| 7 | -0.75306 | -1.59217E-05 | -1.91803E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.431 |  | 0.006 | printed | EMBODIMENT 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.431; the light reaches the eye with -1.00
  diopters.
- Beside the scene the finder shows a bright frame. The frame stands 2.35 mm in front of a prism of
  27.5 mm, is mirrored in at the diagonal of the prism between surface 5 and 6, and is seen through
  the same eyepiece (table "frame system" in the patent, not drawn here).
- The table was read by an AI from the text of the patent and traced before it was taken.
