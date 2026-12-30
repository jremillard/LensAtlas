# Head-up display lens, 4 elements, f/1.25

- lens: US4232943A/example-4
- source: US4232943A
- example: EXAMPLE IV, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.25
- half_field_deg: 10.0
- wavelength_um: 0.5876
- reading: AI

## Description

A collimating magnifier for a head-up display, by Pilkington, of the Petzval form: a front part, a
wide air space and a rear part, with a field flattening lens near the display tube. It has a weak
meniscus lens in the front part. The table starts at the side of the pilot. The scale is a focal
length of 100.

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
| 1 | 150.787 | 8.688 | 1.62040 / 60.3 | element 23 |
| 2 | -565.064 | 12.698 | air |  |
| 3 | -69.808 | 4.277 | 1.51742 / 52.2 | element 24 |
| 4 | -73.358 | 65.04 | air |  |
| 5 | 49.807 | 18.045 | 1.51650 / 64.2 | element 25 |
| 6 | 320.733 | 42.481 | air |  |
| 7 | -38.163 | 1.711 | 1.74877 / 27.8 | element 26 |
| 8 | -106.497 | 1.725535 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.7 | printed | text.md, EXAMPLE IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths, of the whole lens and of the single elements, are about 0.4 % longer
  than printed. That fits if the patent calculated at the green light of the display tube with the
  indexes for that color. The table has the indexes at the d line.
- The printed focal lengths of the single elements follow from the table: 23: 192.7, 24: -4731.8,
  25: 111.6, 26: -80.3 mm.
- Lengths are given for a focal length of 100. The table names no unit; millimeters are used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
