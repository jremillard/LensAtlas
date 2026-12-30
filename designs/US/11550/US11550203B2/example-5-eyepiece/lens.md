# Viewfinder eyepiece, 4 elements, 18.72 mm

- lens: US11550203B2/example-5-eyepiece
- source: US11550203B2
- example: Example 5, observation optical system, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.72
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 4 elements and four aspheric surfaces. The focal length is
18.72 mm. It shows the display of an electronic viewfinder. The glass block is a prism that also
sends light of the eye to the line of sight detection system. The table gives 1 positions.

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
| 1 | 0 | infinity | 18.72 | 2.11 | 1.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | -202.682 | 3 | 1.76802 / 49.2 | element 1, asphere |
| 4 | 128.381 | 0.5 | air |  |
| 5 | 10.149 | 5.49 | 1.76802 / 49.2 | element 2, asphere |
| 6 | 100.513 | 0.81 | air |  |
| 7 | 77.355 | 3 | 1.6355 / 23.9 | element 3 |
| 8 | 6.247 | 3.18 | air | asphere |
| 9 | 11.214 | 5.33 | 1.76802 / 49.2 | element 4, asphere |
| 10 | -45.774 | d10 | air |  |
| 11 | infinity | 10 | 1.65844 / 50.9 | prism, unfolded |
| 12 | infinity | 1.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.00393E-04 | -2.3279E-06 | 1.55572E-08 | -4.4031E-11 |
| 5 | -0.972705 | -2.12458E-04 | 1.8492E-06 | -9.0805E-09 | 1.93848E-11 |
| 8 | -0.695456 | -5.9139E-04 | 4.13474E-06 | -2.54986E-08 | -5.8197E-12 |
| 9 | -0.151121 | -2.3714E-04 | 7.84258E-07 | -3.54325E-09 | -1.94097E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.72 | mm | 0.05 | printed | example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the eye: the light runs from the eye to the display. The pupil of the eye is the stop.
- The setting for 0 dioptres shows the display at infinity, the one for -1 dioptre 1 m in front of
  the eye. In the table that is a negative object distance, because the reversed light runs towards
  that point behind the lens; +2 dioptres is a point behind the eye.
- Calculated image distances behind the last surface: 1.92 mm, printed 1.92 mm for the display. One
  dioptre moves the image by 0.35 mm, so the printed settings are good to about half a dioptre.
- The text also prints settings for -1 and +2 dioptres (d2 1.77 and 0.50, d10 1.54 and 2.81). They
  do not fit the direction and size of the shift, so only the setting for 0 dioptres stands here.
- The table was read by an AI from the text of the patent and traced before it was taken.
