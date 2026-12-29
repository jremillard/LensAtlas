# Zoom lens, 9 elements, 1 to 2.16 mm, f/1.5 to 1.9

- lens: US6683730B2/embodiment-1
- source: US6683730B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 2.16
- f_number: 1.5 to 1.9
- half_field_deg: 59.1 to 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Precision Co., Ltd. from the patent "Variable-focus lens system". It has 9
elements with spherical surfaces only. The focal length is 1 to 2.16 mm at f/1.5 to 1.9, with a half
field of 59.1 to 25.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d6 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 1.5 | 59.1 | 3.852 | 1.916 | 1.447536 |
| 2 | 2.16 | 1.9 | 25.2 | 0.763 | 0.514 | 2.850394 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.921 | 0.278 | 1.834 / 37.2 | element 1 |
| 2 | 1.98 | 1.333 | air |  |
| 3 | -4.847 | 0.25 | 1.48749 / 70.2 | element 2 |
| 4 | 3.208 | 0.767 | 1.84666 / 23.8 | element 3 |
| 5 | 18.836 | d5 | air |  |
| 6 | infinity | d6 | air | stop in the patent, stop |
| 7 | 9.439 | 0.461 | 1.713 / 53.9 | 6 in the patent, element 4 |
| 8 | -6.869 | 0.028 | air | 7 in the patent |
| 9 | 5.39 | 0.542 | 1.8061 / 40.9 | 8 in the patent, element 5 |
| 10 | -20.029 | 0.292 | air | 9 in the patent |
| 11 | -3.736 | 0.25 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 11.094 | 0.789 | air | 11 in the patent |
| 13 | 21.438 | 0.547 | 1.801 / 35 | 12 in the patent, element 7 |
| 14 | -4.219 | 0.028 | air | 13 in the patent |
| 15 | 3.303 | 0.25 | 1.84666 / 23.8 | 14 in the patent, element 8 |
| 16 | 1.678 | 1.17 | 1.497 / 81.6 | 15 in the patent, element 9 |
| 17 | -79.926 | 0 | air | 16 in the patent |
| 18 | infinity | 0.972 | 1.49782 / 66.8 | 17 in the patent |
| 19 | infinity | d19 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 2.16 | mm | 0.00864 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
