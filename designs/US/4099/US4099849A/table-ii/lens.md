# Camera lens, 8 elements, 28.7 mm, f/2

- lens: US4099849A/table-ii
- source: US4099849A
- example: Table II in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.7
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle objective". It has 8 elements with
spherical surfaces only. The focal length is 28.7 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.55 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.57 | 2.435 | 1.5168 / 64.2 | element 1 |
| 2 | 19.187 | 8.508 | air |  |
| 3 | -118.121 | 4.797 | 1.7995 / 42.3 | element 2 |
| 4 | -53.498 | 4 | air |  |
| 5 | 18.556 | 2.18 | 1.5831 / 59.5 | element 3 |
| 6 | 12.336 | 10.615 | air |  |
| 7 | 50.12 | 2.159 | 1.8306 / 36.5 | element 4 |
| 8 | -160.5232 | 2.581 | air |  |
| 9 | -22.59 | 10.883 | 1.76 / 47.5 | element 5 |
| 10 | -21.05 | 0.135 | air |  |
| 11 | 51.8954 | 3.257 | 1.8467 / 23.8 | element 6 |
| 12 | 26.298 | 2.239 | air |  |
| 13 | 77.064 | 7 | 1.8042 / 46.5 | element 7 |
| 14 | -18.57 | 1.5 | 1.8052 / 25.5 | element 8 |
| 15 | -51.214 | 39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.7 | mm | 0.1 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 39 | mm | 0.15 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the picture size 24 x 36 mm.
- The table is for an object at infinity. For an object at 178 mm the space after surface 4 is 0.25
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
