# Zoom viewfinder, 0.55 to 0.94 times

- lens: US4834513A/embodiment-3
- source: US4834513A
- example: Embodiment 3 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 25.8 to 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Albada type zoom finder". It has 4
elements and 1 aspheric surface and shows the scene 0.55 to 0.94 times as large as the bare eye sees
it.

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
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 | half field (deg) |
|---|---|---|---|
| 1 | 0.8 | 12.1 | 25.8 |
| 2 | 5.9 | 8.2 | not given |
| 3 | 9.8 | 3.1 | 14.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8 | 6.2 | 1.49216 / 57.5 | element 1 |
| 2 | -186.88 | d2 | air | asphere |
| 3 | -800 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 12.27 | d4 | air |  |
| 5 | -46.55 | 1 | 1.49216 / 57.5 | element 3 |
| 6 | 20.97 | 6.5 | air |  |
| 7 | 32.5 | 2 | 1.60311 / 60.7 | element 4 |
| 8 | -27.27 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.8E-06 | -1E-08 | -2.6E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.55 |  | 0.012 | printed | Embodiment 3 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.72 |  | 0.012 | printed | Embodiment 3 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.94 |  | 0.012 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.550, 0.719, 0.941 in the positions 1 to 3;
  the light reaches the eye with -0.49 diopters.
- Surface 6 carries a half mirror (Albada finder) that shows the eye a bright frame, which lies on
  surface 7. This file is the light from the scene, which passes the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
