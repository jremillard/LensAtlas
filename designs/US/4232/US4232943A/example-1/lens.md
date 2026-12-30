# Head-up display lens, 5 elements, f/1.08

- lens: US4232943A/example-1
- source: US4232943A
- example: EXAMPLE I, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.08
- half_field_deg: 10.0
- wavelength_um: 0.5876
- reading: AI

## Description

A collimating magnifier for a head-up display, by Pilkington, of the Petzval form: a front part, a
wide air space and a rear part, with a field flattening lens near the display tube. It has two parts
in front, the second of them a negative lens hollow on both sides. The table starts at the side of
the pilot. The scale is a focal length of 100.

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
| 1 | 146.608 | 18.774 | 1.62040 / 60.3 | element 1 |
| 2 | -132.244 | 2.772 | air |  |
| 3 | -115.569 | 2.903 | 1.74842 / 27.8 | element 2 |
| 4 | 744.569 | 0.138 | air |  |
| 5 | 117.416 | 13.396 | 1.68880 / 49.5 | element 3 |
| 6 | -1530.615 | 89.823 | air |  |
| 7 | 38.031 | 11.087 | 1.74400 / 44.7 | element 4 |
| 8 | 4964.771 | 4.404 | air |  |
| 9 | -140.909 | 1.106 | 1.70035 / 30.3 | element 5 |
| 10 | 46.98 | 5.85339 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The printed focal lengths of the single elements follow from the table: 1: 115.0, 2: -133.5, 3:
  158.8, 4: 51.5, 5: -50.2 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
