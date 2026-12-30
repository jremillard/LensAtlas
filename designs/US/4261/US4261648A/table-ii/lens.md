# Zoom lens, 12 elements, 0.59 to 1.637 mm, f/1.2

- lens: US4261648A/table-ii
- source: US4261648A
- example: TABLE II in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.59 to 1.637
- f_number: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vockenhuber; Karl from the patent "Pancratic objective". It has 12 elements with
spherical surfaces only. The focal length is 0.59 to 1.637 mm at f/1.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d13 | d24 |
|---|---|---|---|---|---|---|
| 1 | 0.59 | 1.2 | 0.046 | 1.055 | 0.578 | 0.6912108 |
| 2 | 1 | 1.2 | 0.584 | 0.748 | 0.348 | 0.6913852 |
| 3 | 1.637 | 1.2 | 0.907 | 0.194 | 0.578 | 0.6921867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.397 | 0.106 | 1.805 / 25.4 | element 1 |
| 2 | 1.968 | 0.143 | air |  |
| 3 | 2.585 | 0.304 | 1.603 / 60.6 | element 2 |
| 4 | -13.657 | 0.006 | air |  |
| 5 | 1.7 | 0.36 | 1.651 / 55.9 | element 3 |
| 6 | -70.269 | d6 | air |  |
| 7 | infinity | 0.059 | 1.713 / 53.8 | element 4 |
| 8 | 0.836 | 0.165 | air |  |
| 9 | -2.796 | 0.056 | 1.643 / 58 | element 5 |
| 10 | 0.897 | 0.149 | 1.847 / 23.8 | element 6 |
| 11 | 2.697 | d11 | air |  |
| 12 | 2.375 | 0.137 | 1.691 / 54.7 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.155 | air | stop |
| 15 | 1.504 | 0.186 | 1.62 / 60.3 | element 8 |
| 16 | -6.705 | 0.006 | air |  |
| 17 | 0.864 | 0.145 | 1.62 / 60.3 | element 9 |
| 18 | 2.12 | 0.205 | air |  |
| 19 | -1.686 | 0.14 | 1.847 / 23.8 | element 10 |
| 20 | 0.895 | 0.261 | air |  |
| 21 | 9.224 | 0.174 | 1.713 / 53.8 | element 11 |
| 22 | -0.963 | 0.006 | air |  |
| 23 | 0.905 | 0.124 | 1.717 / 48 | element 12 |
| 24 | 4.502 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.59 | mm | 0.00236 | printed | TABLE II in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | TABLE II in text.md |
| f_3 | focal length | position 3 | 1.637 | mm | 0.00655 | printed | TABLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a middle focal length of 1.
- The space s6 is printed as a variable and a fixed part with the diaphragm between them.
- The focal length of the second group is printed as -0.307 here. The table gives -0.807, as in the
  next table.
- The table was read by an AI from the text of the patent and traced before it was taken.
