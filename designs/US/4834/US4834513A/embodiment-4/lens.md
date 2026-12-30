# Zoom viewfinder, 0.5 to 0.87 times

- lens: US4834513A/embodiment-4
- source: US4834513A
- example: Embodiment 4 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.7 to 15.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Albada type zoom finder". It has 4
elements and 1 aspheric surface and shows the scene 0.5 to 0.87 times as large as the bare eye sees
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
| 1 | 0.5 | 12 | 28.7 |
| 2 | 5.5 | 8.2 | not given |
| 3 | 9.3 | 3.2 | 15.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.28 | 6.4 | 1.49216 / 57.5 | element 1 |
| 2 | -106.24 | d2 | air | asphere |
| 3 | -468.14 | 1 | 1.72 / 50.25 | element 2 |
| 4 | 11.53 | d4 | air |  |
| 5 | -28.33 | 1 | 1.49216 / 57.5 | element 3 |
| 6 | 24.83 | 6.6 | air |  |
| 7 | infinity | 0.6 | 1.51633 / 64.15 | plate or prism, drawn straight |
| 8 | infinity | 0.3 | air |  |
| 9 | 40.57 | 2.7 | 1.62299 / 58.14 | element 4 |
| 10 | -24.58 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 9.42E-06 | -8.7E-09 | 2.74E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.5 |  | 0.012 | printed | Embodiment 4 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.66 |  | 0.012 | printed | Embodiment 4 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.87 |  | 0.012 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.500, 0.661, 0.873 in the positions 1 to 3;
  the light reaches the eye with -0.51 diopters.
- Surface 6 carries a half mirror (Albada finder) that shows the eye a bright frame, which lies on
  surface 7. This file is the light from the scene, which passes the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
