# Zoom viewfinder, 0.46 to 0.82 times

- lens: US4834513A/embodiment-1
- source: US4834513A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 28.9 to 15.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Olympus Optical Co., Ltd. from the patent "Albada type zoom finder". It has 4
elements and 1 aspheric surface and shows the scene 0.46 to 0.82 times as large as the bare eye sees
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
| 1 | 0.3 | 12.2 | 28.9 |
| 2 | 5.3 | 8.4 | not given |
| 3 | 9.1 | 3.4 | 15.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.23 | 6.5 | 1.49216 / 57.5 | element 1 |
| 2 | -59.87 | d2 | air | asphere |
| 3 | -400 | 1 | 1.72 / 43.7 | element 2 |
| 4 | 11.12 | d4 | air |  |
| 5 | -17.27 | 1 | 1.49216 / 57.5 | element 3 |
| 6 | 33.5 | 7.8 | air |  |
| 7 | 48.9 | 2 | 1.6968 / 55.52 | element 4 |
| 8 | -24.58 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.43E-05 | -1.5E-08 | 6E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.46 |  | 0.012 | printed | Embodiment 1 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.61 |  | 0.012 | printed | Embodiment 1 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.82 |  | 0.012 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.461, 0.614, 0.821 in the positions 1 to 3;
  the light reaches the eye with -0.52 to -0.50 diopters.
- Surface 6 carries a half mirror (Albada finder) that shows the eye a bright frame, which lies on
  surface 7. This file is the light from the scene, which passes the mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
