# Head-up display lens, 5 elements, f/0.8

- lens: US4232943A/example-5
- source: US4232943A
- example: EXAMPLE V, in text.md
- type: eyepiece
- elements: 5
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
wide air space and a rear part, with a field flattening lens near the display tube. It has two
positive lenses in front and a weak meniscus behind them. The table starts at the side of the pilot.
The scale is a focal length of 100.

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
| 1 | 443.085 | 7.971 | 1.63854 / 55.5 | element 35 |
| 2 | 15816.588 | 0.145 | air |  |
| 3 | 105.648 | 16.667 | 1.71300 / 53.8 | element 36 |
| 4 | 348.241 | 15.217 | air |  |
| 5 | -192.474 | 5.072 | 1.48749 / 70.4 | element 37 |
| 6 | -231.826 | 91.487 | air |  |
| 7 | 35.45 | 20.29 | 1.78443 / 43.9 | element 38 |
| 8 | 115.49 | 4.007 | air |  |
| 9 | 94.291 | 1.739 | 1.74842 / 27.8 | element 39 |
| 10 | 36.232 | 8.054074 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The printed focal lengths of the single elements follow from the table: 35: 713.8, 36: 206.8, 37:
  -2428.5, 38: 58.7, 39: -79.6 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
