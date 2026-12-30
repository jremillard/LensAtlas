# Viewfinder eyepiece, 3 elements, 18.7 mm

- lens: US11550203B2/example-1-eyepiece
- source: US11550203B2
- example: Example 1, observation optical system, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 18.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 3 elements and four aspheric surfaces. The focal length is
18.7 mm. It shows the display of an electronic viewfinder. The glass block is a prism that also
sends light of the eye to the line of sight detection system. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 23 in front of surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | setting (dioptres) | object distance | focal length | d2 | d8 |
|---|---|---|---|---|---|
| 1 | 0 | infinity | 18.7 | 1.45 | 2.72 |
| 2 | -1 | -977 | not given | 1.8 | 2.36 |
| 3 | 2 | 523 | not given | 0.62 | 3.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 13.712 | 6 | 1.76802 / 49.2 | element 1, asphere |
| 4 | -187.742 | 0.15 | air |  |
| 5 | 16.198 | 2.2 | 1.6355 / 23.9 | element 2, asphere |
| 6 | 5.523 | 3.52 | air | asphere |
| 7 | 14.293 | 4.45 | 1.76802 / 49.2 | element 3, asphere |
| 8 | -58.83 | d8 | air |  |
| 9 | infinity | 7.5 | 1.834 / 37.2 | prism, unfolded |
| 10 | infinity | 2.4 | air |  |
| 11 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.8327 | 1.51941E-05 | 4.23288E-07 | -3.98958E-09 | 1.14377E-11 |
| 5 | -7.67553 | -2.88147E-04 | 3.08918E-06 | -1.32371E-08 | 1.78749E-11 |
| 6 | -1.89824 | -4.0132E-05 | 1.6502E-06 | 8.03262E-09 | -8.75967E-11 |
| 7 | -0.701803 | -8.40229E-05 | 6.12255E-07 | -7.74356E-09 | 4.1824E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.05 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the eye: the light runs from the eye to the display. The pupil of the eye is the stop.
- The setting for 0 dioptres shows the display at infinity, the one for -1 dioptre 1 m in front of
  the eye. In the table that is a negative object distance, because the reversed light runs towards
  that point behind the lens; +2 dioptres is a point behind the eye.
- Calculated image distances behind the last surface: 0.70, 0.71, 0.48 mm, printed 0.7 mm for the
  display. One dioptre moves the image by 0.35 mm, so the printed settings are good to about half a
  dioptre.
- Examples 9 and 10 have the same lenses with another glass block.
- The table was read by an AI from the text of the patent and traced before it was taken.
