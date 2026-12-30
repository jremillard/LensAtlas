# Viewfinder eyepiece, 4 elements, 16.75 mm

- lens: US11550203B2/example-11-eyepiece
- source: US11550203B2
- example: Example 11, observation optical system, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 16.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 4 elements and four aspheric surfaces. The focal length is
16.75 mm. It shows the display of an electronic viewfinder. The glass block is a prism that also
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

| position | setting (dioptres) | object distance | focal length | d2 | d10 |
|---|---|---|---|---|---|
| 1 | 0 | infinity | 16.75 | 1.05 | 1.85 |
| 2 | -1 | -977 | not given | 1.34 | 1.56 |
| 3 | 2 | 523 | not given | 0.5 | 2.4 |
| 4 | -4 | -227 | not given | 2.22 | 0.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 14.988 | 3.62 | 1.5348 / 55.7 | element 1, asphere |
| 4 | 199.217 | 0.2 | air |  |
| 5 | 24.619 | 5.51 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -33.755 | 0.2 | air |  |
| 7 | 30.413 | 2.65 | 1.6355 / 23.9 | element 3 |
| 8 | 5.788 | 3.32 | air | asphere |
| 9 | 9.853 | 5.5 | 1.6935 / 53.2 | element 4, asphere |
| 10 | 804.888 | d10 | air |  |
| 11 | infinity | 5 | 1.834 / 37.2 | prism, unfolded |
| 12 | infinity | 0.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -1.71727E-04 | 1.43175E-07 |
| 5 | 0 | 2.1495E-05 | -2.09458E-07 |
| 8 | -0.999847 | 1.21742E-04 | 0 |
| 9 | 0 | -1.55543E-04 | -1.15473E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.75 | mm | 0.05 | printed | example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the eye: the light runs from the eye to the display. The pupil of the eye is the stop.
- The setting for 0 dioptres shows the display at infinity, the one for -1 dioptre 1 m in front of
  the eye. In the table that is a negative object distance, because the reversed light runs towards
  that point behind the lens; +2 dioptres is a point behind the eye.
- Calculated image distances behind the last surface: 0.05, 0.06, 0.05, 0.02 mm, printed 0.06 mm for
  the display. One dioptre moves the image by 0.28 mm, so the printed settings are good to about
  half a dioptre.
- The table was read by an AI from the text of the patent and traced before it was taken.
