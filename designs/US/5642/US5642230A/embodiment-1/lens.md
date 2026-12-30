# Zoom viewfinder, angular magnification 0.317 to 0.578

- lens: US5642230A/embodiment-1
- source: US5642230A
- example: Embodiment 1 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera by Ricoh with four or five plastic lenses. A half mirror
inside makes a bright frame float in the view, as in an Albada finder.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 2.3 mm for
  drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | angular magnification | d2 | d4 |
|---|---|---|---|
| 1 | 0.317 | 0.4 | 10.75 |
| 2 | 0.578 | 7.05 | 4.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.661 | 5.96 | 1.49154 | element 1 |
| 2 | -26.15 | d2 | air | asphere |
| 3 | -97.802 | 1.3 | 1.49154 | element 2 |
| 4 | 5.73 | d4 | air | asphere |
| 5 | -5.13 | 1.3 | 1.49154 | element 3, asphere |
| 6 | 58 | 6.3 | air | asphere |
| 7 | infinity | 2.63 | 1.49154 | flat side; the frame marks are seen by reflection, element 4 |
| 8 | -8.05 | 0 | air | asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -13.327 | 6.393E-06 | -1.118E-08 | 0 |
| 4 | -0.2 | -1.622E-04 | 3.234E-06 | 0 |
| 5 | -1.48 | -4.54E-04 | -5.01E-05 | 2.73E-07 |
| 6 | 156.146 | -1.199E-04 | -8.52E-06 | 0 |
| 8 | -2.968 | -5.011E-04 | 1.763E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.317 |  | 0.0063 | printed | Embodiment 1 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.578 |  | 0.0116 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An Albada finder: light from the eye side is reflected at surface 6, so that a bright frame
  printed near the last lens floats in the view. The table gives the path of the straight light; the
  frame uses the same surfaces.
- Only the index of the acrylic (1.49154) is printed, not its Abbe number.
- The light leaves with -1.1, -1.1 dioptres (1/m; negative: as from an object in front of the eye)
  at the two positions. One wrong radius would change that by much more, so it checks the whole
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
