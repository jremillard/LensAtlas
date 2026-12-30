# Camera lens, 9 elements, 28.7 mm, f/1.9

- lens: US3975090A/table-1
- source: US3975090A
- example: Table I in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.7
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Optigon Research & Development Corporation from the patent "Wide angle objective".
It has 9 elements with spherical surfaces only. The focal length is 28.7 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.6845 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.387 | 2.435 | 1.5168 / 64.2 | element 1 |
| 2 | 18.755 | 8.5083 | air |  |
| 3 | -119.389 | 7.167 | 1.7995 / 42.3 | element 2 |
| 4 | -52.877 | 4 | air |  |
| 5 | 18.178 | 2.18 | 1.5831 / 59.5 | element 3 |
| 6 | 12.456 | 9.369 | air |  |
| 7 | 49.0379 | 2.159 | 1.8306 / 36.5 | element 4 |
| 8 | -123.776 | 2.581 | air |  |
| 9 | -22.141 | 6 | 1.747 / 27.5 | element 5 |
| 10 | -109.562 | 5.774 | 1.762 / 40.3 | element 6 |
| 11 | -21.131 | 0.135 | air |  |
| 12 | 55.725 | 2.454 | 1.8467 / 23.8 | element 7 |
| 13 | 26.386 | 2.239 | air |  |
| 14 | 76.751 | 6 | 1.8042 / 46.5 | element 8 |
| 15 | -22.374 | 1.5 | 1.8052 / 25.5 | element 9 |
| 16 | -54.363 | 39.07668 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.7 | mm | 0.17 | printed | Table I in text.md |
| f_a | focal length of the first two lenses | surfaces 1 to 4 | -329.5 | mm | 1.3 | printed | text.md, below Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is between elements L3 and L4.
- For near objects the space between L2 and L3 changes. The text names 0.20 to 4.72 mm for infinity
  to 178.4 mm; the table has 4.00 mm.
- The table prints 41.687 mm to the film. From the table the light comes together at 39.08 mm, and
  this distance is used here. The description and claim 6 have the same numbers. The calculated
  focal length is 28.86 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
