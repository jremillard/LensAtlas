# Camera lens, 8 elements, 100 mm, f/1.9

- lens: US3942875A/table-3
- source: US3942875A
- example: Table III in text.md
- type: camera lens
- elements: 8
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
8 elements with spherical surfaces only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 7.9775 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.584 | 13.12 | 1.713 / 53.9 | element 1 |
| 2 | 606.1 | 0.1 | air |  |
| 3 | 44.062 | 5.901 | 1.805 / 25.4 | element 2 |
| 4 | 29.686 | 12.165 | 1.743 / 49.3 | element 3 |
| 5 | 50.109 | 3.8 | air |  |
| 6 | -384.628 | 2.478 | 1.72 / 29.3 | element 4 |
| 7 | 27.19 | 15.955 | air |  |
| 8 | 79.129 | 10.759 | 1.743 / 49.3 | element 5 |
| 9 | -25.062 | 3.5 | 1.64 / 60.2 | element 6 |
| 10 | -209.527 | 0.144 | air |  |
| 11 | 156.254 | 3.57 | 1.65 / 39.3 | element 7 |
| 12 | 34.143 | 7.989 | 1.532 / 49 | element 8 |
| 13 | -718.936 | 41.53694 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is behind the second lens group, that is in this space.
- The table prints 40.0 mm to the film. From the table the light comes together at 41.54 mm, and
  this distance is used here. The description and claim 2 have the same numbers. No single changed
  digit was found that settles it.
- For a near object (393 mm) the space after surface 10 is 37.820 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
