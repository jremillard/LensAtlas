# Camera lens, 7 elements, 6.13 mm, f/2.2

- lens: US5459615A/example-2
- source: US5459615A
- example: Example 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.13
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Miniature fixed-focal-length lens
system". It has 7 elements with spherical surfaces only. The focal length is 6.13 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.508 | 1 | 1.713 / 53.9 | element 1 |
| 2 | 4.838 | 2 | air |  |
| 3 | 31.435 | 2 | 1.80518 / 25.5 | element 2 |
| 4 | 80.325 | 5 | air |  |
| 5 | -12.134 | 2 | 1.713 / 53.9 | element 3 |
| 6 | -7.279 | 2 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -5.195 | 2.5 | 1.785 / 43.7 | element 4 |
| 9 | -6 | 0.2 | air |  |
| 10 | 9.789 | 2.3 | 1.785 / 43.7 | element 5 |
| 11 | -20.227 | 0.7 | air |  |
| 12 | -9.415 | 1.5 | 1.84666 / 23.9 | element 6 |
| 13 | 13.991 | 0.8 | air |  |
| 14 | 42.13 | 2.5 | 1.7725 / 49.6 | element 7 |
| 15 | -10.832 | 1 | air |  |
| 16 | infinity | 4.2 | 1.51633 / 64.1 | plate |
| 17 | infinity | 6.977832 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.13 | mm | 0.0245 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front group (surfaces 1 to 6) can be moved out of the light. The rear group alone then has a
  printed focal length of 11.98 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
