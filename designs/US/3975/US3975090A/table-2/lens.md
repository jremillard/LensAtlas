# Camera lens, 9 elements, 35 mm, f/1.9

- lens: US3975090A/table-2
- source: US3975090A
- example: Table II in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Optigon Research & Development Corporation from the patent "Wide angle objective".
It has 9 elements with spherical surfaces only. The focal length is 35 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.59 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.6 | 7 | 1.487 / 70.4 | element 1 |
| 2 | 170.29 | 0.3 | air |  |
| 3 | 34.231 | 2.985 | 1.487 / 70.4 | element 2 |
| 4 | 11.567 | 6 | air |  |
| 5 | 67.235 | 2 | 1.569 / 56 | element 3 |
| 6 | 25.201 | 6.171 | air |  |
| 7 | 46.077 | 3.2 | 1.806 / 40.7 | element 4 |
| 8 | -644.608 | 7.931 | air |  |
| 9 | -34.424 | 2.358 | 1.762 / 26.6 | element 5 |
| 10 | -829.911 | 1.35 | air |  |
| 11 | -47.763 | 4.832 | 1.757 / 47.7 | element 6 |
| 12 | -19.289 | 4.7 | air |  |
| 13 | 41.514 | 3 | 1.667 / 33.1 | element 7 |
| 14 | 35.544 | 1.9 | air |  |
| 15 | 64.725 | 8 | 1.717 / 48 | element 8 |
| 16 | -22.414 | 2.7 | 1.805 / 25.5 | element 9 |
| 17 | -56.648 | 39.56 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.18 | printed | Table II in text.md |
| bf | paraxial focus from the last surface |  | 39.56 | mm | 0.2 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- The table is for an object at infinity. For an object at 258 mm the space after surface 12 is 0.10
  mm and the image distance is 44.16 mm.
- In the text the glass of element 6 stands one line too low, behind surface 12.
- The calculated focal length is 35.16 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
