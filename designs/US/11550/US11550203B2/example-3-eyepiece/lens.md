# Viewfinder eyepiece, 3 elements, 19.28 mm

- lens: US11550203B2/example-3-eyepiece
- source: US11550203B2
- example: Example 3, observation optical system, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 19.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 3 elements and three aspheric surfaces. The focal length
is 19.28 mm. It shows the display of an electronic viewfinder. The glass block is a prism that also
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
| 1 | 0 | infinity | 19.28 | 1.16 | 1.98 |
| 2 | -1 | -977 | not given | 1.58 | 1.56 |
| 3 | 2 | 523 | not given | 0.8 | 2.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 16.724 | 5.27 | 1.85135 / 40.1 | element 1, asphere |
| 4 | -36.577 | 1.12 | air |  |
| 5 | -33.437 | 2.65 | 1.6355 / 23.9 | element 2 |
| 6 | 7.971 | 3.47 | air | asphere |
| 7 | 19.285 | 5.11 | 1.85135 / 40.1 | element 3, asphere |
| 8 | -24.766 | d8 | air |  |
| 9 | infinity | 12 | 1.65844 / 50.9 | prism, unfolded |
| 10 | infinity | 2.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -8.37321E-05 | -4.91699E-08 |
| 6 | -0.7143 | -2.40436E-04 | 0 |
| 7 | 0 | -6.65184E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.28 | mm | 0.05 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the eye: the light runs from the eye to the display. The pupil of the eye is the stop.
- The setting for 0 dioptres shows the display at infinity, the one for -1 dioptre 1 m in front of
  the eye. In the table that is a negative object distance, because the reversed light runs towards
  that point behind the lens; +2 dioptres is a point behind the eye.
- Calculated image distances behind the last surface: 2.22, 2.26, 2.59 mm, printed 2.22 mm for the
  display. One dioptre moves the image by 0.37 mm, so the printed settings are good to about half a
  dioptre.
- Examples 2 and 8 have the same lenses. In example 2 the glass block is 15 mm long and the printed
  last distance (0.76 mm) does not fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
