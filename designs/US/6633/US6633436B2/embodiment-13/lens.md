# Zoom lens for a projector, 12 elements, 33.21 to 43.14 mm, f/1.7 to 2

- lens: US6633436B2/embodiment-13
- source: US6633436B2
- example: Embodiment 13, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.21 to 43.14
- f_number: 1.7 to 2
- half_field_deg: 25.8 to 20.4
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Canon for a projector with three liquid crystal panels. Six groups: the first
and the last stand still, the four between them move. The first group is negative, so there is room
behind the lens for the prism that joins the red, green and blue pictures. 12 elements, all
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 33.21 | 1.7 | 25.8 | 13.91 | 4.59 | 8.43 | 9.15 | 0.8 | 0.337 |
| 2 | 38.24 | not given | not given | 7.37 | 3.15 | 10.1 | 9.47 | 6.8 | 0.3348 |
| 3 | 43.14 | 2 | 20.4 | 2.43 | 1.57 | 12.11 | 9.23 | 11.54 | 0.3386 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.88 | 4.53 | 1.62299 / 58.2 | element 1 |
| 2 | -203.535 | 0.19 | air |  |
| 3 | 77.886 | 2.2 | 1.60311 / 60.6 | element 2 |
| 4 | 29.019 | 10.28 | air |  |
| 5 | -51.129 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 72.055 | 6.42 | air |  |
| 7 | 155.18 | 2.38 | 1.83400 / 37.2 | element 4 |
| 8 | -460.59 | d8 | air |  |
| 9 | 91.883 | 4.03 | 1.83400 / 37.2 | element 5 |
| 10 | -70.037 | 0.84 | air |  |
| 11 | -44.031 | 1.3 | 1.74077 / 27.8 | element 6 |
| 12 | -373.716 | d12 | air |  |
| 13 | 49.461 | 5.11 | 1.71300 / 53.9 | element 7 |
| 14 | -89.177 | 2.92 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 44.404 | 1.1 | 1.51823 / 58.9 | element 8 |
| 17 | 23.468 | d17 | air |  |
| 18 | -19.174 | 1.5 | 1.76182 / 26.5 | element 9 |
| 19 | 83.649 | 9.55 | 1.51633 / 64.1 | element 10 |
| 20 | -26.279 | 0.19 | air |  |
| 21 | -115.308 | 4.86 | 1.69680 / 55.5 | element 11 |
| 22 | -38.499 | d22 | air |  |
| 23 | 62.358 | 6.48 | 1.78590 / 44.2 | element 12 |
| 24 | -202.353 | 15 | air |  |
| 25 | infinity | 32 | 1.51633 / 64.1 | prism that joins the three colors |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.21 | mm | 0.133 | printed | Table 13 in text.md |
| f_2 | focal length | position 2 | 38.24 | mm | 0.153 | printed | Table 13 in text.md |
| f_3 | focal length | position 3 | 43.14 | mm | 0.173 | printed | Table 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 82.00 for the thickness of the prism (surface 25). It is 32.00, as in
  embodiments 9 to 11: with 82 mm the image would lie inside the prism.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.337, 0.335 and 0.339 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
