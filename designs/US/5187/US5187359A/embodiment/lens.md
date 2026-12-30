# Camera lens, 15 elements, 26.1471 mm, f/2.713

- lens: US5187359A/embodiment
- source: US5187359A
- example: Embodiment in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.1471
- f_number: 2.713
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Electronic imaging device for use with
photographic cameras for minimizing astigmatism". It has 15 elements with spherical surfaces only.
The focal length is 26.1471 mm at f/2.713.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.706 | 1.6 | 1.84666 / 23.78 | element 1 |
| 2 | 32.794 | 0.08 | air |  |
| 3 | 34.017 | 3.6 | 1.60311 / 60.7 | element 2 |
| 4 | -296.631 | 0.15 | air |  |
| 5 | 27.395 | 2.9 | 1.6968 / 55.52 | element 3 |
| 6 | 126.296 | 13.857 | air |  |
| 7 | 94.281 | 0.9 | 1.834 / 37.16 | element 4 |
| 8 | 9.358 | 2.5 | air |  |
| 9 | -13.184 | 0.9 | 1.7432 / 49.31 | element 5 |
| 10 | 13.184 | 2.2 | 1.84666 / 23.78 | element 6 |
| 11 | -93.335 | 0.6 | air |  |
| 12 | 47.879 | 1.6 | 1.834 / 37.16 | element 7 |
| 13 | -98.202 | 1.3 | air |  |
| 14 | infinity | 1.6 | air | stop |
| 15 | 13.864 | 2.8 | 1.70154 / 41.21 | element 8 |
| 16 | -68.497 | 0.46 | air |  |
| 17 | -13.78 | 6 | 1.80518 / 25.43 | element 9 |
| 18 | 20.917 | 0.38 | air |  |
| 19 | 54.935 | 2.8 | 1.6968 / 55.52 | element 10 |
| 20 | -14.935 | 0.15 | air |  |
| 21 | 31.293 | 2.5 | 1.6968 / 55.52 | element 11 |
| 22 | -31.293 | 13.15 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.15 | element 12 |
| 24 | infinity | 4.8 | 1.54771 / 62.83 | element 13 |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.7 | 1.51633 / 64.15 | element 14 |
| 27 | infinity | 0.31 | air |  |
| 28 | infinity | 0.6 | 1.48749 / 70.2 | element 15 |
| 29 | infinity | 0.06409347 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.1471 | mm | 0.105 | printed | Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Zoom lens of an electronic camera. The patent prints one position only.
- Surfaces 24 and 25 are the block with the thin half mirror (0.15 mm, tilted 45 degrees), surfaces
  23 and 26 to 29 are filters and cover glass. The half mirror itself is not in the table.
- The space behind surface 21 is printed as "d_11". Used here: d_21.
- The table was read by an AI from the text of the patent and traced before it was taken.
