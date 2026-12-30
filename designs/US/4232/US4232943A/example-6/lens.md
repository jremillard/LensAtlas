# Head-up display lens, 8 elements, f/1.1

- lens: US4232943A/example-6
- source: US4232943A
- example: EXAMPLE VI, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A collimating magnifier for a head-up display, by Pilkington, of the Petzval form: a front part, a
wide air space and a rear part, with a field flattening lens near the display tube. It has a prism
block for mixing in a second display and the face plate of the display tube. The table starts at the
side of the pilot. The scale is a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 338.43 | 5.328 | 1.48749 / 70.41 | element 45 |
| 2 | 1200.222 | 0.355 | air |  |
| 3 | 123.338 | 15.484 | 1.48749 / 70.41 | element 46 |
| 4 | -220.187 | 3.552 | air |  |
| 5 | -152.639 | 3.374 | 1.80518 / 25.43 | element 47 |
| 6 | -253.324 | 87.036 | air |  |
| 7 | 64.22 | 19.581 | 1.71500 / 53.83 | element 48 |
| 8 | -962.743 | 7.773 | air |  |
| 9 | infinity | 15.096 | 1.80518 / 25.43 | element 49 |
| 10 | infinity | 13.155 | 1.62096 / 35.90 | element 50 |
| 11 | infinity | 4.7 | air |  |
| 12 | -71.339 | 1.539 | 1.80518 / 25.43 | element 51 |
| 13 | 246.062 | 1.576 | air |  |
| 14 | infinity | 2.495 | 1.52249 / 59.48 | element 52 |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE VI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The printed focal lengths of the single elements follow from the table: 45: 964.9, 46: 164.6, 47:
  -484.2, 48: 84.9, 51: -68.5 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
