# Projection television lens with gap for a mirror, 41.09 mm F/4.5, embodiment 24

- lens: US5442484A/embodiment-24
- source: US5442484A
- example: Embodiment 24, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 41.09
- f_number: 4.5
- half_field_deg: 43.82
- magnification: -0.06897
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with liquid crystal panels, by Mitsubishi Electric. There is
a long gap between the front group and the rest, so that a mirror fits inside the lens and folds the
light path: the set becomes thin. The lens looks at the panel straight on (telecentric), through a
glass block that stands for the prisms that join red, green and blue.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 516.177 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.79216 | 25.38 | 1.69680/55.5 |  |
| 2 | 2311.34846 | 0.1 | air |  |
| 3 | 256.97749 | 2.4 | 1.61293/37.0 |  |
| 4 | 70.07194 | 16.36 | air |  |
| 5 | 375.71609 | 2.4 | 1.63854/55.4 |  |
| 6 | 52.65455 | 88.23 | air |  |
| 7 | 479.9176 | 50 | 1.80518/25.5 |  |
| 8 | -125.41794 | 1.64 | air |  |
| 9 | infinity | 64.29 | air | stop |
| 10 | -101.85108 | 13.84 | 1.80518/25.5 |  |
| 11 | 85.33577 | 22.52 | 1.73400/51.1 |  |
| 12 | -91.14216 | 0.1 | air |  |
| 13 | 1107.96055 | 7.29 | 1.69350/50.8 |  |
| 14 | -250.34875 | 0.33 | air |  |
| 15 | 162.38709 | 24.48 | 1.69350/50.8 |  |
| 16 | -7552.93986 | 20 | air |  |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | 16.43764 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.09 | mm | 0.164 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. Its distance is calculated from the printed magnification 14.5, and so
  is the distance of the panel behind the last surface.
- The printed indices are those of the yellow d line; the printed focal lengths fit the green e
  line, so they are about 0.2 % (whole lens) and 0.6 % (first group) shorter than calculated.
- Focal length of the first group: printed -72.39, calculated -72.78.
- The table was read by an AI from the text of the patent and traced before it was taken.
