# Schematic model of the human eye with aspheric faces (Schwiegerling)

- lens: US6089711A/eye-model
- source: US6089711A
- example: Table 2, in text.md
- type: model of the human eye
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A model of the human eye used to design contact lenses. The cornea and the lens of the eye have
aspheric faces, and the index of the eye lens is the same everywhere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8 | 0.55 | 1.3771 / 57.1 | cornea, front, asphere |
| 2 | 6.5 | 3.05 | 1.3374 / 61.3 | cornea, back; the pupil lies at the front of the eye lens, asphere |
| 3 | 11.03 | 4 | 1.42 / 47.7 | eye lens, front, stop, asphere |
| 4 | -5.72 | 16.6 | 1.336 / 61.1 | eye lens, back; to the retina, vitreous, asphere |
| 5 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.25 |
| 2 | -0.25 |
| 3 | -4.3 |
| 4 | -1.17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface |  | 16.6 | mm | 0.07 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent couples this eye with contact lenses of plain and of gradient index (Table 3). Those
  are not written here: the text does not say how the printed step of the index is measured, and
  with the printed radii the contact lenses do not bring the focus to the retina.
- The pupil is taken at the front of the eye lens. The text only says that it is the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
