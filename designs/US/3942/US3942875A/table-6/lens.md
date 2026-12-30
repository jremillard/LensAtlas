# Camera lens, 7 elements, 135 mm, f/2

- lens: US3942875A/table-6
- source: US3942875A
- example: Table VI in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ponder & Best, Inc. from the patent "Wide aperture long focal length lens". It has
7 elements with spherical surfaces only. The focal length is 135 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 13.2455 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.645 | 14.1 | 1.60729 / 59.5 | element 1 |
| 2 | infinity | 0.369 | air |  |
| 3 | 50.03 | 11.841 | 1.5168 / 64.2 | element 2 |
| 4 | 100.33 | 5.017 | air |  |
| 5 | -233.12 | 4.05 | 1.80518 / 25.5 | element 3 |
| 6 | 46.807 | 26.491 | air |  |
| 7 | 126.394 | 5.684 | 1.71736 / 29.5 | element 4 |
| 8 | -59.478 | 6.934 | air |  |
| 9 | -37.419 | 3.645 | 1.64769 / 33.8 | element 5 |
| 10 | -338.4 | 1.16 | air |  |
| 11 | -144.915 | 4.725 | 1.80518 / 25.5 | element 6 |
| 12 | -70.159 | 3.921 | air |  |
| 13 | -70.863 | 2.16 | 1.71736 / 20.5 | element 7 |
| 14 | -149.48 | 39.92 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | Table VI in text.md |
| bf | paraxial focus from the last surface |  | 39.92 | mm | 0.15 | printed | Table VI in text.md |
| f_corr | focal length of the last two lenses | surfaces 11 to 14 | 1195 | mm | 4.8 | printed | text.md, below Table VI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is behind the second lens group, that is in this space.
- The space after surface 10 is not in the table; the text gives 1.16 mm for infinity and 15.82 mm
  for an object at 1688 mm.
- Radius R9 is printed as 037.419 in the description and as -37.419 in the claim.
- The table was read by an AI from the text of the patent and traced before it was taken.
