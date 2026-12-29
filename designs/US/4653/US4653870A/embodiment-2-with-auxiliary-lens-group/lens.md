# Camera lens, 6 elements, 100 mm, f/3.6

- lens: US4653870A/embodiment-2-with-auxiliary-lens-group
- source: US4653870A
- example: Embodiment 2, with the auxiliary lens group, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 28.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact vari-focal photographic lens
system". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.6, with a
half field of 28.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.775 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.6419 | 9.1366 | 1.7725 / 49.66 | element 1 |
| 2 | 79.6905 | 4.8055 | air |  |
| 3 | -138.0254 | 2.5426 | 1.78472 / 25.71 | element 2 |
| 4 | 62.9575 | 7.2829 | air |  |
| 5 | 71.0279 | 9.9741 | 1.8061 / 40.95 | element 3 |
| 6 | -123.21 | 4.621 | air |  |
| 7 | infinity | 19.747 | air | stop |
| 8 | -22.7189 | 2.5426 | 1.50137 / 56.4 | element 4 |
| 9 | -34.2129 | 1.8935 | air |  |
| 10 | -8522.683 | 8.8648 | 1.757 / 47.87 | element 5 |
| 11 | -58.1729 | 7.327 | air |  |
| 12 | -71.4369 | 10.1704 | 1.69895 / 30.12 | element 6 |
| 13 | 643.505 | 30.954015 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2, with the auxiliary lens group in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.955 | mm | 0.124 | printed | lens table of Embodiment 2, with the auxiliary lens group in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
