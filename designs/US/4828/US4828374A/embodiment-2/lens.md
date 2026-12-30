# Viewfinder, 0.55 times

- lens: US4828374A/embodiment-2
- source: US4828374A
- example: Embodiment 2 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Konica Corporation from the patent "Albada type inverted Galileo finder". It has 3
elements and 2 aspheric surfaces and shows the scene 0.55 times as large as the bare eye sees it.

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
| 1 | -80 | 2 | 1.492 | element 1 |
| 2 | 11 | 6 | air | asphere |
| 3 | 36.6 | 8 | 1.492 | element 2 |
| 4 | 200 | 4 | air |  |
| 5 | infinity | 6 | 1.492 | element 3 |
| 6 | -24.65 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.9 |
| 6 | -5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.55 |  | 0.006 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.551; the light reaches the eye with -0.78
  diopters.
- This is the path of the picture itself. The finder also shows a bright frame, by reflection at
  surface 3 and from a frame evaporated on surface 5; that second path is not entered.
- The patent prints no Abbe numbers. A radius of 0.1 x 10^20 means flat.
- The table was read by an AI from the text of the patent and traced before it was taken.
