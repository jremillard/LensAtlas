# Head-up display lens, 6 elements, f/0.8

- lens: US4232943A/example-2
- source: US4232943A
- example: EXAMPLE II, in text.md
- type: eyepiece
- elements: 6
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
wide air space and a rear part, with a field flattening lens near the display tube. It has a prism
behind the last positive lens, through which a second (standby) display can be mixed in. The table
starts at the side of the pilot. The scale is a focal length of 100.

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
| 1 | 132.916 | 15.676 | 1.51650 / 64.2 | element 6 |
| 2 | 1088.136 | 16.692 | air |  |
| 3 | -154.232 | 5.08 | 1.62096 / 35.9 | element 7 |
| 4 | -215.741 | 0.29 | air |  |
| 5 | 113.331 | 21.191 | 1.51650 / 64.2 | element 8 |
| 6 | infinity | 71.847 | air |  |
| 7 | 50.157 | 13.063 | 1.71300 / 53.8 | element 9 |
| 8 | 205.75 | 2.758 | air |  |
| 9 | infinity | 29.668 | 1.80518 / 25.4 | element 12 |
| 10 | 81.543 | 3.632 | air |  |
| 11 | infinity | 2.148 | 1.62040 / 60.3 | element 11 |
| 12 | infinity | 0.5943639 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The numbers in brackets in the table (34.835, 2.339) belong to the channel of the standby display.
  They are not used here.
- The rows with 29.668 mm hold the prism 12 and the lens 10, cemented and of the same glass.
- The printed focal lengths of the single elements follow from the table: 6: 291.5, 7: -899.6, 8:
  219.4, 9: 89.9, 10: -101.3 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
