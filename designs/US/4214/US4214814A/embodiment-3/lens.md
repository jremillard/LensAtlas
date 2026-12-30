# Camera lens, 8 elements, 98.672 to 100 mm, f/2

- lens: US4214814A/embodiment-3
- source: US4214814A
- example: Table 3 (Embodiment 3) in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 98.672 to 100
- f_number: 2
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A portrait lens by Minolta with adjustable softness. Moving the rear group back lets the outer rays
miss the focus, and the picture gets a soft glow while the focus stays in place. It has 8 elements.
The focal length is 100 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d11 | d15 |
|---|---|---|---|
| 1 | 100 | 5.88 | 51.87626 |
| 2 | 98.672 | 10.59 | 45.21843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71 | 8.24 | 1.713 / 53.9 | element 1 |
| 2 | 298 | 0.12 | air |  |
| 3 | 38.382 | 11.76 | 1.67 / 57.1 | element 2 |
| 4 | 69.065 | 2.94 | air |  |
| 5 | 126.921 | 3.76 | 1.733 / 28.4 | element 3 |
| 6 | 30.84 | 17.65 | air |  |
| 7 | -44.129 | 2.35 | 1.6645 / 35.8 | element 4 |
| 8 | 99.881 | 7.06 | 1.67 / 47.2 | element 5 |
| 9 | -199.402 | 0.24 | air |  |
| 10 | 96.485 | 5.88 | 1.7106 / 43.3 | element 6 |
| 11 | -46.007 | d11 | air |  |
| 12 | -33.648 | 3.29 | 1.5762 / 41.4 | element 7 |
| 13 | -61.806 | 0.12 | air |  |
| 14 | -225.224 | 5.88 | 1.6935 / 53.4 | element 8 |
| 15 | -89.867 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Table 3 (Embodiment 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the sharp setting (d11 = 5.88), position 2 the soft setting (d11 = 10.59, told in
  the text). The blur on the axis grows accordingly; that is wanted. The printed powers of the rear
  group follow.
- The text says that the diaphragm normally stands where the main ray of half the field crosses the
  axis, without a number.
- The table was read by an AI from the text of the patent and traced before it was taken.
