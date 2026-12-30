# Camera lens, 6 elements, 99.704 to 100 mm, f/2.8

- lens: US4214814A/embodiment-1
- source: US4214814A
- example: Table 1 (Embodiment 1) in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 99.704 to 100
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

| position | focal length | d7 | d11 |
|---|---|---|---|
| 1 | 100 | 3.53 | 86.87359 |
| 2 | 99.704 | 8.24 | 81.79542 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.602 | 8.84 | 1.7495 / 49.2 | element 1 |
| 2 | -236.814 | 10 | air |  |
| 3 | -47.868 | 3.29 | 1.6477 / 33.9 | element 2 |
| 4 | 50.192 | 7.49 | air |  |
| 5 | -80.85 | 2.59 | 1.5407 / 46.8 | element 3 |
| 6 | 48.841 | 10.94 | 1.72 / 50.3 | element 4 |
| 7 | -34.352 | d7 | air |  |
| 8 | -32.005 | 3.29 | 1.5762 / 41.4 | element 5 |
| 9 | -57.007 | 0.12 | air |  |
| 10 | -262.488 | 5.88 | 1.6935 / 53.4 | element 6 |
| 11 | -69.722 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.55 | printed | Table 1 (Embodiment 1) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 87.38 | mm | 0.55 | printed | text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 82.3 | mm | 0.55 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the sharp setting (d7 = 3.53), position 2 the soft setting (d7 = 8.24, told in the
  text). The blur on the axis grows accordingly; that is wanted. The printed powers of the rear
  group follow.
- The text says that the diaphragm normally stands where the main ray of half the field crosses the
  axis, without a number.
- The table gives a focal length of 99.50 and an image distance of 86.87 (printed: 100 and 87.38),
  so one number of the front group is misprinted. A radius r7 of -34.452 instead of -34.352 would
  bring both within 0.01, r6 = 49.841 instead of 48.841 within 0.02. Neither is certain, so the
  table stays as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
