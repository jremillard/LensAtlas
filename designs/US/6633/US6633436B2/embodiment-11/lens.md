# Zoom lens for a projector, 12 elements, 36.52 to 43.81 mm, f/2 to 2.2

- lens: US6633436B2/embodiment-11
- source: US6633436B2
- example: Embodiment 11, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.52 to 43.81
- f_number: 2 to 2.2
- half_field_deg: 23.5 to 20.1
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
| 1 | 36.52 | 2 | 23.5 | 8.59 | 2.03 | 2.85 | 12.17 | 0.59 | 0.7485 |
| 2 | 40.4 | not given | not given | 4.08 | 1.51 | 3.8 | 12.41 | 4.42 | 0.7557 |
| 3 | 43.81 | 2.2 | 20.1 | 0.67 | 0.99 | 4.74 | 12.25 | 7.56 | 0.7585 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 309.395 | 3.35 | 1.65844 / 50.9 | element 1 |
| 2 | -188.927 | 0.19 | air |  |
| 3 | 51.996 | 2.2 | 1.60311 / 60.6 | element 2 |
| 4 | 24.057 | 8.8 | air |  |
| 5 | -46.4 | 1.7 | 1.51633 / 64.1 | element 3 |
| 6 | 206.471 | 3.03 | air |  |
| 7 | 82.675 | 1.8 | 1.83400 / 37.2 | element 4 |
| 8 | 170.474 | d8 | air |  |
| 9 | 71.248 | 3.51 | 1.79952 / 42.2 | element 5 |
| 10 | -71.248 | 0.91 | air |  |
| 11 | -38.872 | 1.3 | 1.69895 / 30.1 | element 6 |
| 12 | -138.142 | d12 | air |  |
| 13 | 37.928 | 4.18 | 1.69680 / 55.5 | element 7 |
| 14 | -92.148 | 3.95 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 76.399 | 1.1 | 1.51633 / 64.1 | element 8 |
| 17 | 20.701 | d17 | air |  |
| 18 | -15.886 | 1.55 | 1.76182 / 26.5 | element 9 |
| 19 | 169.542 | 8.27 | 1.51633 / 64.1 | element 10 |
| 20 | -21.741 | 0.19 | air |  |
| 21 | -241.004 | 5.43 | 1.69680 / 55.5 | element 11 |
| 22 | -39.919 | d22 | air |  |
| 23 | 77.964 | 6.17 | 1.78590 / 44.2 | element 12 |
| 24 | -117.685 | 15 | air |  |
| 25 | infinity | 32 | 1.51633 / 64.1 | prism that joins the three colors |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.52 | mm | 0.146 | printed | Table 11 in text.md |
| f_2 | focal length | position 2 | 40.4 | mm | 0.162 | printed | Table 11 in text.md |
| f_3 | focal length | position 3 | 43.81 | mm | 0.175 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves out the glass of element 10 (n10, surface 19). It is taken as 1.51633 / 64.1,
  the glass of this element in embodiments 9, 10 and 13. With it the three printed focal lengths
  come out and the picture stays in one place at all three positions; without it the focal length is
  141 mm.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.748, 0.756 and 0.758 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
