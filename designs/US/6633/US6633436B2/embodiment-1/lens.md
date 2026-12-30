# Zoom lens for a projector, 12 elements, 36.82 to 43.79 mm, f/2 to 2.2

- lens: US6633436B2/embodiment-1
- source: US6633436B2
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.82 to 43.79
- f_number: 2 to 2.2
- half_field_deg: 23.5 to 20.05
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.82 | 2 | 23.5 | 10.14 | 9.48 | 1.21 | 10.99 | 0.64 | 1.0758 |
| 2 | 40.48 | not given | not given | 6.22 | 9.57 | 2.57 | 10 | 4.1 | 1.0529 |
| 3 | 43.79 | 2.2 | 20.05 | 3.12 | 9.71 | 3.88 | 8.71 | 7.04 | 1.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.009 | 3.7 | 1.69948 / 55.5 | element 1 |
| 2 | -150.157 | 0.19 | air |  |
| 3 | 88.754 | 1.6 | 1.49830 / 81.5 | element 2 |
| 4 | 24.376 | 7.9 | air |  |
| 5 | -39.809 | 1.41 | 1.62479 / 53.2 | element 3 |
| 6 | -395.586 | d6 | air |  |
| 7 | -78.55 | 2.03 | 1.88761 / 40.8 | element 4 |
| 8 | -44.689 | 0.19 | air |  |
| 9 | 45.662 | 3.88 | 1.83876 / 37.2 | element 5 |
| 10 | -125.463 | 0.91 | air |  |
| 11 | -52.983 | 1.22 | 1.64373 / 34.5 | element 6 |
| 12 | 362.465 | d12 | air |  |
| 13 | 50.177 | 4.01 | 1.60524 / 60.6 | element 7 |
| 14 | -52.478 | d14 | air |  |
| 15 | -685.927 | 0.96 | 1.60678 / 38.0 | element 8 |
| 16 | 26.337 | d16 | air |  |
| 17 | -17.123 | 1.54 | 1.70384 / 30.1 | element 9 |
| 18 | 156.935 | 9.08 | 1.49830 / 81.5 | element 10 |
| 19 | -23.029 | 0.19 | air |  |
| 20 | -138.128 | 4.76 | 1.66120 / 50.9 | element 11 |
| 21 | -38.693 | d21 | air |  |
| 22 | 71.912 | 6.66 | 1.72333 / 46.0 | element 12 |
| 23 | -114.881 | 15.36 | air |  |
| 24 | infinity | 37.46 | 1.51805 / 64.1 | prism that joins the three colors |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.82 | mm | 0.331 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 40.48 | mm | 0.364 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 43.79 | mm | 0.394 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The word "Stop" stands beside surface 14 in the table, between this surface and the next. The text
  says that the stop belongs to the third group and moves with it, so it is put on surface 14, the
  last one of the group.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  1.076, 1.053 and 1.030 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The calculated focal lengths are 36.53, 40.22, 43.57 mm, up to 0.8 percent below the printed ones.
  The reason is not known. The image stays in one place with the table as printed, so nothing was
  changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent says that its indices are for the d line. In embodiments 1 to 5 they are those of the
  e line (546.1 nm): 1.69948 / 55.5 is the glass that embodiments 9 and 12 print as 1.69680 / 55.5.
  The focal lengths change by less than 0.1 percent with it.
