# Zoom lens for a projector, 11 elements, 28.72 to 34.16 mm, f/2 to 2.15

- lens: US6633436B2/embodiment-12
- source: US6633436B2
- example: Embodiment 12, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.72 to 34.16
- f_number: 2 to 2.15
- half_field_deg: 23.5 to 20.1
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Canon for a projector with three liquid crystal panels. Six groups: the first
and the last stand still, the four between them move. The first group is negative, so there is room
behind the lens for the prism that joins the red, green and blue pictures. 11 elements, all
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 | d14 | d19 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.72 | 2 | 23.5 | 10.89 | 1.97 | 3.66 | 9.08 | 0.43 | 0.7465 |
| 2 | 31.56 | not given | not given | 7.41 | 1.61 | 4.56 | 8.75 | 3.69 | 0.7516 |
| 3 | 34.16 | 2.15 | 20.1 | 4.78 | 1.13 | 5.41 | 8.48 | 6.22 | 0.7566 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.939 | 3.56 | 1.69680 / 55.5 | element 1 |
| 2 | -184.657 | 0.15 | air |  |
| 3 | 59.099 | 1.25 | 1.49700 / 81.5 | element 2 |
| 4 | 18.435 | 6.76 | air |  |
| 5 | -37.784 | 1.05 | 1.60311 / 60.6 | element 3 |
| 6 | -211.938 | d6 | air |  |
| 7 | 51.032 | 2.58 | 1.83400 / 37.2 | element 4 |
| 8 | -66.105 | 1.36 | air |  |
| 9 | -26.535 | 0.95 | 1.59551 / 39.2 | element 5 |
| 10 | -965.558 | d10 | air |  |
| 11 | 32.606 | 3.49 | 1.69680 / 55.5 | element 6 |
| 12 | -46.656 | d12 | air |  |
| 13 | 57.031 | 0.75 | 1.59551 / 39.2 | element 7 |
| 14 | 18.369 | d14 | air |  |
| 15 | -12.626 | 1.2 | 1.69895 / 30.1 | element 8 |
| 16 | 98.834 | 6.67 | 1.49700 / 81.5 | element 9 |
| 17 | -17.485 | 0.15 | air |  |
| 18 | -93.906 | 4 | 1.69680 / 55.5 | element 10 |
| 19 | -29.798 | d19 | air |  |
| 20 | 56.671 | 4.66 | 1.80400 / 46.6 | element 11 |
| 21 | -112.106 | 12 | air |  |
| 22 | infinity | 26 | 1.51633 / 64.1 | prism that joins the three colors |
| 23 | infinity | 0 | air |  |
| 24 | infinity | 0.7 | 1.76000 / 55.0 | plate in front of the panel |
| 25 | infinity | 0 | air |  |
| 26 | infinity | 0.2 | 1.50000 / 65.0 | plate in front of the panel |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 2.3 | 1.49000 / 65.0 | plate in front of the panel |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.72 | mm | 0.115 | printed | Table 12 in text.md |
| f_2 | focal length | position 2 | 31.56 | mm | 0.126 | printed | Table 12 in text.md |
| f_3 | focal length | position 3 | 34.16 | mm | 0.137 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 906 for the radius of surface 18, and "-93." stands alone at the end of the line
  before it. The number was torn in two: it is -93.906. With 906 the focal length is 23.3 mm.
- The patent prints 1.69890 / 55.5 for the glass of element 6. It is 1.69680 / 55.5, as for elements
  1 and 10. With both corrections the focal length is 28.7186 mm; the patent prints 28.71816.
- The word "Stop" stands beside surface 12 in the table, between this surface and the next. The text
  says that the stop belongs to the third group and moves with it, so it is put on surface 12, the
  last one of the group.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.747, 0.752 and 0.757 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
