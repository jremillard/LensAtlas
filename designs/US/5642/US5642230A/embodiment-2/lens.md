# Zoom viewfinder, angular magnification 0.317 to 0.58

- lens: US5642230A/embodiment-2
- source: US5642230A
- example: Embodiment 2 in text.md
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
| 1 | 0.317 | 0.4 | 10.46 |
| 2 | 0.58 | 6.76 | 4.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.128 | 6.22 | 1.49154 | element 1 |
| 2 | -26.217 | d2 | air | asphere |
| 3 | -90.16 | 1.2 | 1.49154 | element 2 |
| 4 | 5.444 | d4 | air | asphere |
| 5 | -5.268 | 1.3 | 1.49154 | element 3, asphere |
| 6 | 57.285 | 6.3 | air | asphere |
| 7 | infinity | 2.8 | 1.49154 | flat side; the frame marks are seen by reflection, element 4 |
| 8 | -8.114 | 0 | air | asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -15.5 | 5.976E-06 | -1.143E-08 |
| 4 | -0.272 | -1.465E-04 | 4.533E-06 |
| 5 | -1.481 | -4.42E-04 | -5.08E-05 |
| 6 | 145.417 | -1.289E-04 | -8.124E-06 |
| 8 | -2.982 | -4.982E-04 | 1.621E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.317 |  | 0.0063 | printed | Embodiment 2 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye 15 mm behind the last surface | 0.58 |  | 0.0116 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An Albada finder: light from the eye side is reflected at surface 6, so that a bright frame
  printed near the last lens floats in the view. The table gives the path of the straight light; the
  frame uses the same surfaces.
- Only the index of the acrylic (1.49154) is printed, not its Abbe number.
- The light leaves with -1.0, -0.9 dioptres (1/m; negative: as from an object in front of the eye)
  at the two positions. One wrong radius would change that by much more, so it checks the whole
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
