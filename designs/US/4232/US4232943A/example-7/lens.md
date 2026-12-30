# Head-up display lens, 8 elements, f/1.104

- lens: US4232943A/example-7
- source: US4232943A
- example: EXAMPLE VII, in text.md
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.104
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
| 1 | 171.49 | 6.803 | 1.48749 / 70.41 | element 45 |
| 2 | 846.481 | 0.363 | air |  |
| 3 | 125.746 | 13.606 | 1.48749 / 70.41 | element 46 |
| 4 | -301.45 | 3.628 | air |  |
| 5 | -201.061 | 3.447 | 1.80518 / 25.43 | element 47 |
| 6 | -462.319 | 87.076 | air |  |
| 7 | 60.234 | 19.955 | 1.71300 / 53.83 | element 48 |
| 8 | -464.676 | 0.363 | air |  |
| 9 | infinity | 15.42 | 1.80518 / 25.43 | element 49 |
| 10 | infinity | 6.794 | 1.62096 / 36.18 | element 50 |
| 11 | infinity | 7.987 | air |  |
| 12 | -73.347 | 1.814 | 1.69895 / 30.07 | element 51 |
| 13 | 110.728 | 3.131 | air |  |
| 14 | infinity | 2.5 | 1.62041 / 60.33 | element 52 |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The printed focal lengths of the single elements follow from the table: 45: 439.7, 46: 183.9, 47:
  -444.5, 48: 76.0, 51: -62.9 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
