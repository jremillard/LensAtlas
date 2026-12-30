# Camera lens, 8 elements, 5.22 mm, f/2.2

- lens: US5459615A/example-3
- source: US5459615A
- example: Example 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Miniature fixed-focal-length lens
system". It has 8 elements with spherical surfaces only. The focal length is 5.22 mm at f/2.2.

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
| 1 | 27.972 | 1 | 1.80235 / 46.7 | element 1 |
| 2 | 4.946 | 2 | air |  |
| 3 | 32.27 | 1.8 | 1.71736 / 29.5 | element 2 |
| 4 | -20.734 | 0.2 | air |  |
| 5 | 63.372 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 11.673 | 5 | air |  |
| 7 | -26.807 | 2 | 1.51742 / 52.2 | element 4 |
| 8 | -6.907 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -5.275 | 2.5 | 1.785 / 43.7 | element 5 |
| 11 | -6 | 0.2 | air |  |
| 12 | 9.789 | 2.3 | 1.785 / 43.7 | element 6 |
| 13 | -20.227 | 0.7 | air |  |
| 14 | -9.415 | 1.5 | 1.84666 / 23.9 | element 7 |
| 15 | 13.991 | 0.8 | air |  |
| 16 | 42.13 | 2.5 | 1.7725 / 49.6 | element 8 |
| 17 | -11.014 | 1 | air |  |
| 18 | infinity | 4.2 | 1.51633 / 64.1 | plate |
| 19 | infinity | 6.823608 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.048 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front group (surfaces 1 to 8) can be moved out of the light. The rear group alone then has a
  printed focal length of 11.94 mm.
- The printed focal length `f` of 5.22 mm is doubtful: the table gives 5.26 mm, and the printed
  values of the two groups give 0.44 x 11.94 = 5.25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
