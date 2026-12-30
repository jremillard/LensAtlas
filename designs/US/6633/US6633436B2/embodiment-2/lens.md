# Zoom lens for a projector, 12 elements, 36.75 to 43.75 mm, f/2.3 to 2.6

- lens: US6633436B2/embodiment-2
- source: US6633436B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.75 to 43.75
- f_number: 2.3 to 2.6
- half_field_deg: 23.55 to 20.1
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
| 1 | 36.75 | 2.3 | 23.55 | 8.58 | 12.92 | 1.38 | 9.4 | 0.6 | 0.887 |
| 2 | 40.26 | not given | not given | 5.82 | 13.68 | 3.08 | 8.47 | 1.84 | 0.8624 |
| 3 | 43.75 | 2.6 | 20.1 | 3.41 | 14.4 | 4.9 | 7.48 | 2.69 | 0.8548 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.035 | 2.7 | 1.83876 / 37.2 | element 1 |
| 2 | -1008.216 | 0.15 | air |  |
| 3 | 45.214 | 1.5 | 1.48898 / 70.2 | element 2 |
| 4 | 18.609 | 7.56 | air |  |
| 5 | -39.519 | 1.3 | 1.66966 / 48.3 | element 3 |
| 6 | 155.163 | d6 | air |  |
| 7 | -115.925 | 1.81 | 1.83876 / 37.2 | element 4 |
| 8 | -56.016 | 0.15 | air |  |
| 9 | 40.127 | 4.76 | 1.81028 / 40.9 | element 5 |
| 10 | -41.022 | 0.2 | air |  |
| 11 | -38.226 | 1.2 | 1.85415 / 23.8 | element 6 |
| 12 | -146.297 | d12 | air |  |
| 13 | 64.718 | 3.14 | 1.59119 / 61.1 | element 7 |
| 14 | -44.978 | d14 | air |  |
| 15 | -98.593 | 0.85 | 1.48898 / 70.2 | element 8 |
| 16 | 27.276 | d16 | air |  |
| 17 | -16.187 | 1.54 | 1.73365 / 28.5 | element 9 |
| 18 | 61.13 | 8.63 | 1.48898 / 70.2 | element 10 |
| 19 | -22.973 | 0.15 | air |  |
| 20 | -117.987 | 4.2 | 1.66120 / 50.9 | element 11 |
| 21 | -37.794 | d21 | air |  |
| 22 | 66.049 | 6.55 | 1.72350 / 43.7 | element 12 |
| 23 | -83.79 | 12 | air |  |
| 24 | infinity | 35 | 1.51805 / 64.1 | prism that joins the three colors |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.75 | mm | 0.331 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 40.26 | mm | 0.362 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 43.75 | mm | 0.394 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The word "Stop" stands beside surface 14 in the table, between this surface and the next. The text
  says that the stop belongs to the third group and moves with it, so it is put on surface 14, the
  last one of the group.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.887, 0.862 and 0.855 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The calculated focal lengths are 36.64, 40.15, 43.65 mm, up to 0.3 percent below the printed ones.
  The reason is not known. The image stays in one place with the table as printed, so nothing was
  changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent says that its indices are for the d line. In embodiments 1 to 5 they are those of the
  e line (546.1 nm): 1.69948 / 55.5 is the glass that embodiments 9 and 12 print as 1.69680 / 55.5.
  The focal lengths change by less than 0.1 percent with it.
