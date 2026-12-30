# Camera lens, 14 elements, 100 mm, f/2.8

- lens: US4183625A/embodiment-2
- source: US4183625A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Wide-angle photographic objective". It has 14
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 47
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 12.99 behind surface 15, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.667 | 19.12 | 1.60327 / 60.7 | element 1 |
| 2 | 355.034 | 0.49 | air |  |
| 3 | 147.059 | 4.9 | 1.80454 / 39.5 | element 2 |
| 4 | 59.804 | 17.16 | air |  |
| 5 | 102.941 | 3.92 | 1.80454 / 39.5 | element 3 |
| 6 | 60.294 | 19.61 | air |  |
| 7 | 352.446 | 4.41 | 1.80186 / 44.4 | element 4 |
| 8 | 96.314 | 19.61 | 1.59507 / 35.6 | element 5 |
| 9 | -606.387 | 0.49 | air |  |
| 10 | 121.569 | 3.92 | 1.77279 / 49.4 | element 6 |
| 11 | 63.725 | 16.67 | air |  |
| 12 | 137.76 | 29.9 | 1.77279 / 49.4 | element 7 |
| 13 | -56.618 | 3.92 | 1.52 / 70.1 | element 8 |
| 14 | 281.863 | 12.25 | 1.74077 / 27.7 | element 9 |
| 15 | -755.642 | 25.98 | air |  |
| 16 | -196.275 | 4.41 | 1.79668 / 45.4 | element 10 |
| 17 | 230.392 | 19.61 | 1.51714 / 64.2 | element 11 |
| 18 | -101.407 | 0.49 | air |  |
| 19 | -235.294 | 3.92 | 1.80537 / 25.5 | element 12 |
| 20 | 105.779 | 22.06 | 1.50153 / 56.5 | element 13 |
| 21 | -89.706 | 0.49 | air |  |
| 22 | 1960.784 | 15.69 | 1.58913 / 61.2 | element 14 |
| 23 | -169.466 | 190.3494 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number 2.8 and the angle of view of 94 degrees stand in the text for all embodiments.
- Misprint corrected: the index of the last element is printed as "1058913" and taken as 1.58913.
  The focal length is then 99.99 mm.
- Stop: the text says that it is between the sixth and the seventh component. The middle of the
  space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
