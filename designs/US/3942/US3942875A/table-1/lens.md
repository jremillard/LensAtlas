# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US3942875A/table-1
- source: US3942875A
- example: Table I in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ponder & Best, Inc. from the patent "Wide aperture long focal length lens". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.593 | 8 | 1.589 / 61.3 | element 1 |
| 2 | 249.766 | 0.1 | air |  |
| 3 | 41.335 | 15.463 | 1.517 / 64.2 | element 2 |
| 4 | 165.323 | 3.384 | air |  |
| 5 | -199.985 | 3 | 1.728 / 28.4 | element 3 |
| 6 | 30.244 | 23.427 | air |  |
| 7 | 74.865 | 5.777 | 1.834 / 37.2 | element 4 |
| 8 | -60.832 | 11.625 | air |  |
| 9 | -44.268 | 3.129 | 1.805 / 25.4 | element 5 |
| 10 | -211.08 | 39.012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table I in text.md |
| bf | paraxial focus from the last surface |  | 39.012 | mm | 0.06 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Radii R8 and R9 are printed as +60.832 and +44.268 in the text. Used: -60.832 and -44.268. With
  them the focal length and the image distance are the printed ones, and the lens of Table II has
  the same signs.
- The table was read by an AI from the text of the patent and traced before it was taken.
