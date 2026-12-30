# Camera lens, 9 elements, 28.6 mm, f/1.9

- lens: US4099849A/table-v
- source: US4099849A
- example: Table V in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.6
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle objective". It has 9 elements with
spherical surfaces only. The focal length is 28.6 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 12.3 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.16 | 5.7 | 1.487 / 70.4 | element 1 |
| 2 | 384.104 | 0.3 | air |  |
| 3 | 35.935 | 2.8 | 1.487 / 70.4 | element 2 |
| 4 | 11.488 | 4.032 | air |  |
| 5 | 26.721 | 2 | 1.517 / 64.2 | element 3 |
| 6 | 15.51 | 14.343 | air |  |
| 7 | 39.692 | 3.2 | 1.689 / 31.2 | element 4 |
| 8 | 925.392 | 2.973 | air |  |
| 9 | -76.847 | 2.164 | 1.847 / 23.8 | element 5 |
| 10 | 97.091 | 1.75 | air |  |
| 11 | -75.162 | 4.549 | 1.8 / 42.3 | element 6 |
| 12 | -21.352 | 4.098 | air |  |
| 13 | 37.634 | 2.7 | 1.722 / 29.2 | element 7 |
| 14 | 32.248 | 2 | air |  |
| 15 | 70.613 | 8.4 | 1.641 / 59.8 | element 8 |
| 16 | -18.94 | 2.7 | 1.805 / 25.5 | element 9 |
| 17 | -42.358 | 39.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.6 | mm | 0.12 | printed | Table V in text.md |
| bf | paraxial focus from the last surface |  | 39.2 | mm | 0.15 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the picture size 24 x 36 mm.
- The table is for an object at infinity. For an object at 203 mm the space after surface 12 is 0.1
  mm and the image distance is 43.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
