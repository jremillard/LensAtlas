# Viewfinder eyepiece, 3 elements, 19.45 mm

- lens: US11550203B2/example-4-eyepiece
- source: US11550203B2
- example: Example 4, observation optical system, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 19.45
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 3 elements and four aspheric surfaces. The focal length is
19.45 mm. It shows the display of an electronic viewfinder. The glass block is a prism that also
sends light of the eye to the line of sight detection system. The table gives 4 positions.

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
| 1 | 0 | infinity | 19.45 | 1.51 | 2.82 |
| 2 | -1 | -977 | not given | 1.87 | 2.46 |
| 3 | 2 | 523 | not given | 0.64 | 3.69 |
| 4 | -4 | -227 | not given | 3.22 | 1.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.83 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 14.261 | 6.24 | 1.76802 / 49.2 | element 1, asphere |
| 4 | -195.251 | 0.16 | air |  |
| 5 | 16.845 | 2.29 | 1.6355 / 23.9 | element 2, asphere |
| 6 | 5.744 | 3.66 | air | asphere |
| 7 | 14.864 | 4.63 | 1.76802 / 49.2 | element 3, asphere |
| 8 | -61.184 | d8 | air |  |
| 9 | infinity | 10 | 1.834 / 37.2 | prism, unfolded |
| 10 | infinity | 1.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.8327 | 1.35075E-05 | 3.47912E-07 | -3.03175E-09 | 8.03597E-12 |
| 5 | -7.67553 | -2.56161E-04 | 2.53908E-06 | -1.00591E-08 | 1.25586E-11 |
| 6 | -1.89824 | -3.56772E-05 | 1.35635E-06 | 6.10413E-09 | -6.15443E-11 |
| 7 | -0.701803 | -7.4696E-05 | 5.03229E-07 | -5.88447E-09 | 2.9385E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.45 | mm | 0.05 | printed | example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the eye: the light runs from the eye to the display. The pupil of the eye is the stop.
- The setting for 0 dioptres shows the display at infinity, the one for -1 dioptre 1 m in front of
  the eye. In the table that is a negative object distance, because the reversed light runs towards
  that point behind the lens; +2 dioptres is a point behind the eye.
- Calculated image distances behind the last surface: 1.77, 1.75, 1.64, 1.89 mm, printed 1.78 mm for
  the display. One dioptre moves the image by 0.38 mm, so the printed settings are good to about
  half a dioptre.
- The table was read by an AI from the text of the patent and traced before it was taken.
