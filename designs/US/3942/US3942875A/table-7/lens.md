# Camera lens, 8 elements, 90 mm, f/1.9

- lens: US3942875A/table-7
- source: US3942875A
- example: Table VII in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ponder & Best, Inc. from the patent "Wide aperture long focal length lens". It has
8 elements with spherical surfaces only. The focal length is 90 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 6.3175 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.85 | 5 | 1.678 / 55.5 | element 1 |
| 2 | infinity | 0.234 | air |  |
| 3 | 42.15 | 14.847 | 1.678 / 55.5 | element 2 |
| 4 | 95.62 | 1.4 | air |  |
| 5 | 406.87 | 4.2 | 1.673 / 32.2 | element 3 |
| 6 | 28.95 | 12.635 | air |  |
| 7 | -28.07 | 3 | 1.575 / 41.5 | element 4 |
| 8 | 74.74 | 7 | 1.691 / 54.7 | element 5 |
| 9 | -39.95 | 0.234 | air |  |
| 10 | 200.43 | 3.605 | 1.678 / 55.5 | element 6 |
| 11 | -84.63 | 0.3 | air |  |
| 12 | -279.43 | 15.192 | 1.517 / 64.2 | element 7 |
| 13 | -61.78 | 7.954 | air |  |
| 14 | -48.45 | 3.6 | 1.517 / 64.2 | element 8 |
| 15 | -176.73 | 40.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | Table VII in text.md |
| bf | paraxial focus from the last surface |  | 40.5 | mm | 0.1 | printed | Table VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is behind the second lens group, that is in this space.
- For a near object (404.6 mm) the space after surface 11 is 44.76 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
