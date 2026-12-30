# Viewfinder, 0.65 times

- lens: US4828374A/embodiment-1
- source: US4828374A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Konica Corporation from the patent "Albada type inverted Galileo finder". It has 4
elements and 3 aspheric surfaces and shows the scene 0.65 times as large as the bare eye sees it.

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
- Half field: 14 degrees.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.492 | element 1 |
| 2 | 17.7 | 3.5 | air | asphere |
| 3 | -80 | 6 | 1.492 | element 2 |
| 4 | infinity | 2.3 | air |  |
| 5 | 38.7 | 6 | 1.492 | element 3, asphere |
| 6 | 600 | 2 | air |  |
| 7 | infinity | 6 | 1.492 | element 4 |
| 8 | -42.745 | 1 | air | asphere |
| 9 | infinity | 1 | 1.51633 | plate or prism, drawn straight |
| 10 | infinity | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.4 | 0 |
| 5 | 0 | -1.5E-06 |
| 8 | 0 | 9E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.65 |  | 0.0065 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.654; the light reaches the eye with -1.09
  diopters.
- This is the path of the picture itself. The finder also shows a bright frame, by reflection at
  surface 5 and from a frame evaporated on surface 9; that second path is not entered.
- The patent prints no Abbe numbers. A radius of 0.1 x 10^20 means flat.
- The table was read by an AI from the text of the patent and traced before it was taken.
