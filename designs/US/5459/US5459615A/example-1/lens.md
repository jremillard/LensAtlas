# Camera lens, 8 elements, 5.4 mm, f/2.2

- lens: US5459615A/example-1
- source: US5459615A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Miniature fixed-focal-length lens
system". It has 8 elements with spherical surfaces only. The focal length is 5.4 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.996 | 0.8 | 1.80235 / 46.7 | element 1 |
| 2 | 4.54 | 1.8 | air |  |
| 3 | 29.695 | 1.8 | 1.71736 / 29.5 | element 2 |
| 4 | -14.523 | 0.2 | air |  |
| 5 | -26.075 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 21.03 | 4.6 | air |  |
| 7 | -18.988 | 2 | 1.51742 / 52.2 | element 4 |
| 8 | -6.298 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -5.641 | 2.5 | 1.785 / 43.7 | element 5 |
| 11 | -6.198 | 0.2 | air |  |
| 12 | 8.734 | 2.3 | 1.785 / 43.7 | element 6 |
| 13 | -27.089 | 0.7 | air |  |
| 14 | -8.736 | 1.5 | 1.84666 / 23.9 | element 7 |
| 15 | 12.261 | 0.8 | air |  |
| 16 | 370.62 | 2.5 | 1.7725 / 49.6 | element 8 |
| 17 | -8.18 | 1 | air |  |
| 18 | infinity | 4.2 | 1.51633 / 64.1 | plate |
| 19 | infinity | 6.901156 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.0216 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front group (surfaces 1 to 8) can be moved out of the light. The rear group alone then has a
  printed focal length of 11.97 mm.
- The space d15 is printed with the label d16.
- The table was read by an AI from the text of the patent and traced before it was taken.
