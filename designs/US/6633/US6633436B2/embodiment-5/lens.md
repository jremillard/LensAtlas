# Zoom lens for a projector, 14 elements, 32.33 to 41.71 mm, f/1.8 to 2.2

- lens: US6633436B2/embodiment-5
- source: US6633436B2
- example: Embodiment 5, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.33 to 41.71
- f_number: 1.8 to 2.2
- half_field_deg: 26.35 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Canon for a projector with three liquid crystal panels. Six groups: the first
and the last stand still, the four between them move. The first group is negative, so there is room
behind the lens for the prism that joins the red, green and blue pictures. 14 elements, all
spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d18 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 32.33 | 1.8 | 26.35 | 12.42 | 16.5 | 0.43 | 11.93 | 0.47 | 2.1973 |
| 2 | 37.02 | not given | not given | 7.43 | 15.66 | 3.76 | 10.84 | 4.08 | 2.1811 |
| 3 | 41.71 | 2.2 | 21 | 3.5 | 14.46 | 7.42 | 10.14 | 6.25 | 2.1817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.378 | 4.04 | 1.83876 / 37.2 | element 1 |
| 2 | 457.323 | 0.15 | air |  |
| 3 | 98.832 | 2.33 | 1.56583 / 60.7 | element 2 |
| 4 | 25.566 | 10.89 | air |  |
| 5 | -62.973 | 1.94 | 1.60524 / 60.6 | element 3 |
| 6 | 105.324 | d6 | air |  |
| 7 | -198.885 | 1.48 | 1.81185 / 25.4 | element 4 |
| 8 | 81.038 | 1.2 | air |  |
| 9 | 169.64 | 5.47 | 1.77582 / 49.6 | element 5 |
| 10 | -54.097 | 0.13 | air |  |
| 11 | 36.866 | 5.63 | 1.83876 / 37.2 | element 6 |
| 12 | 1985.139 | d12 | air |  |
| 13 | 203.213 | 4.22 | 1.64233 / 44.9 | element 7 |
| 14 | -26.57 | 1.07 | 1.81185 / 25.4 | element 8 |
| 15 | -60.508 | 0.22 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 179.976 | 1.07 | 1.57365 / 53.0 | element 9 |
| 18 | 26.88 | d18 | air |  |
| 19 | -16.756 | 1.48 | 1.70386 / 30.1 | element 10 |
| 20 | 61.279 | 7.24 | 1.48898 / 70.2 | element 11 |
| 21 | -28.139 | 0.13 | air |  |
| 22 | -85.699 | 3.63 | 1.66120 / 50.9 | element 12 |
| 23 | -39.813 | 0.13 | air |  |
| 24 | 498.715 | 5.19 | 1.66120 / 50.9 | element 13 |
| 25 | -58.433 | d25 | air |  |
| 26 | 99.377 | 7.06 | 1.66966 / 48.3 | element 14 |
| 27 | -73.631 | 10.07 | air |  |
| 28 | infinity | 32.4 | 1.51805 / 64.1 | prism that joins the three colors |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.33 | mm | 0.129 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 37.02 | mm | 0.148 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 41.71 | mm | 0.167 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated. It is
  2.197, 2.181 and 2.182 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent says that its indices are for the d line. In embodiments 1 to 5 they are those of the
  e line (546.1 nm): 1.69948 / 55.5 is the glass that embodiments 9 and 12 print as 1.69680 / 55.5.
  The focal lengths change by less than 0.1 percent with it.
