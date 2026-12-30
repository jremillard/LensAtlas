# Camera lens, 7 elements, 100 mm, f/1.9

- lens: US3942875A/table-2
- source: US3942875A
- example: Table II in text.md
- type: camera lens
- elements: 7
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
7 elements with spherical surfaces only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.7995 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.903 | 9 | 1.589 / 61 | element 1 |
| 2 | 1037.3 | 0.25 | air |  |
| 3 | 41.385 | 14.284 | 1.516 / 64 | element 2 |
| 4 | 63.742 | 3.5 | air |  |
| 5 | -149.908 | 3 | 1.755 / 27.5 | element 3 |
| 6 | 31.213 | 19.599 | air |  |
| 7 | 80.786 | 5.777 | 1.75 / 35 | element 4 |
| 8 | -47.302 | 4.543 | air |  |
| 9 | -42.907 | 2.7 | 1.755 / 27.5 | element 5 |
| 10 | -120.985 | 1 | air |  |
| 11 | 119.884 | 3.5 | 1.74 / 28.2 | element 6 |
| 12 | -71.346 | 2.436 | air |  |
| 13 | -61.984 | 1.6 | 1.785 / 25.6 | element 7 |
| 14 | 166.988 | 40.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 40.5 | mm | 0.1 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is behind the second lens group, that is in this space.
- Radius R12 is printed as +71.346 in Table II and as -71.346 in claim 1. With - the focal length is
  99.96 mm.
- For a near object (605.7 mm) the text names a space of 32.00 mm after surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
