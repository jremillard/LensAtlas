# Camera lens, 6 elements, 100 to 100.44 mm, f/2.8

- lens: US4214814A/embodiment-2
- source: US4214814A
- example: Table 2 (Embodiment 2) in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 100.44
- f_number: 2.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A portrait lens by Minolta with adjustable softness. Moving the rear group back lets the outer rays
miss the focus, and the picture gets a soft glow while the focus stays in place. It has 6 elements.
The focal length is 100 mm at f/2.8.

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

| position | focal length | d6 | d11 |
|---|---|---|---|
| 1 | 100 | 3.53 | 83.19245 |
| 2 | 100.44 | 5.88 | 80.40955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.132 | 11.18 | 1.6214 / 61.3 | element 1 |
| 2 | -224.47 | 14.81 | air |  |
| 3 | -47.446 | 3.53 | 1.7174 / 29.4 | element 2 |
| 4 | 71.402 | 14.86 | air |  |
| 5 | -61.164 | 5.88 | 1.72 / 50.3 | element 3 |
| 6 | -24.427 | d6 | air |  |
| 7 | -21.273 | 2.35 | 1.5407 / 46.8 | element 4 |
| 8 | 58.824 | 11.76 | 1.72 / 50.3 | element 5 |
| 9 | -66.968 | 0.12 | air |  |
| 10 | -1226 | 5.88 | 1.6935 / 53.4 | element 6 |
| 11 | -72 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Table 2 (Embodiment 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the sharp setting (d6 = 3.53), position 2 the soft setting (d6 = 5.88, told in the
  text). The blur on the axis grows accordingly; that is wanted. The printed powers of the rear
  group follow.
- The text says that the diaphragm normally stands where the main ray of half the field crosses the
  axis, without a number.
- The table was read by an AI from the text of the patent and traced before it was taken.
