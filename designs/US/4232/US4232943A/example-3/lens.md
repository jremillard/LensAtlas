# Head-up display lens, 4 elements, f/0.8

- lens: US4232943A/example-3
- source: US4232943A
- example: EXAMPLE III, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.8
- half_field_deg: 10.0
- wavelength_um: 0.5876
- reading: AI

## Description

A collimating magnifier for a head-up display, by Pilkington, of the Petzval form: a front part, a
wide air space and a rear part, with a field flattening lens near the display tube. It has a last
lens that forms one piece with the prism for mixing in a second display. The table starts at the
side of the pilot. The scale is a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.567 | 21.885 | 1.71300 / 53.8 | element 18 |
| 2 | -1506.931 | 7.003 | air |  |
| 3 | -269.096 | 5.107 | 1.58406 / 37.0 | element 19 |
| 4 | -865.06 | 100.672 | air |  |
| 5 | 47.597 | 21.885 | 1.74400 / 44.7 | element 20 |
| 6 | 1714.869 | 0.73 | air |  |
| 7 | infinity | 32.098 | 1.95250 / 21.5 | element 22 |
| 8 | 72.951 | 4.510895 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The last piece holds the prism 22 and the lens 21, cemented and of the same glass.
- The printed focal lengths of the single elements follow from the table: 18: 157.5, 19: -670.9, 20:
  65.4, 21: -76.6 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
