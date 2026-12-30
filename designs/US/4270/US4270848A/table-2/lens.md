# Zoom lens with a zoom range of 14, 18 elements

- lens: US4270848A/table-2
- source: US4270848A
- example: TABLE No. 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens with a very long range: a fixed group in front, two moving groups that change the size
of the picture, and a fixed group behind. The focal length changes 14 times. The patent is about the
two moving groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 24. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | e8 | e15 | e23 |
|---|---|---|---|
| 1 | 1.364 | 68.154 | 3.783 |
| 2 | 18.564 | 48.01 | 6.722 |
| 3 | 37.524 | 21.96 | 13.811 |
| 4 | 45.834 | 6.3 | 21.162 |
| 5 | 48.29 | 0.23 | 24.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1786 | 1.9 | 1.81253 / 25.30 |  |
| 2 | 97 | 0.83 | air |  |
| 3 | 98.85 | 7.2 | 1.62286 / 60.11 |  |
| 4 | -353.02 | 0.1 | air |  |
| 5 | 90.79 | 4.9 | 1.62286 / 60.11 |  |
| 6 | 442.09 | 0.1 | air |  |
| 7 | 66.65 | 5 | 1.62286 / 60.11 |  |
| 8 | 169.85 | e8 | air |  |
| 9 | 181.06 | 1 | 1.79196 / 47.15 |  |
| 10 | 18.98 | 6.1 | air |  |
| 11 | -170.5 | 1 | 1.79196 / 47.15 |  |
| 12 | 183.25 | 2.75 | air |  |
| 13 | -42 | 1 | 1.59129 / 60.9 |  |
| 14 | 26.71 | 3.7 | 1.85504 / 23.64 |  |
| 15 | 182.3 | e15 | air |  |
| 16 | infinity | 1 | 1.79213 / 25.69 |  |
| 17 | 34.59 | 0.2 | air |  |
| 18 | 35.82 | 5.7 | 1.68092 / 55.27 |  |
| 19 | -46.17 | 0.08 | air |  |
| 20 | 53.5 | 2.3 | 1.62529 / 52.87 |  |
| 21 | 399.52 | 0.08 | air |  |
| 22 | 57.92 | 3.2 | 1.62529 / 52.87 |  |
| 23 | -107.48 | e23 | air |  |
| 24 | -25.9 | 1.6 | 1.59129 / 60.9 |  |
| 25 | 20.28 | 4.1 | 1.85504 / 23.64 |  |
| 26 | 335.34 | 4.6 | air |  |
| 27 | 271.5 | 1 | 1.84294 / 29.97 |  |
| 28 | 27.77 | 3.2 | air |  |
| 29 | -188.16 | 3.7 | 1.62286 / 68.11 |  |
| 30 | -19.59 | 0.1 | air |  |
| 31 | 92.01 | 1.3 | 1.79213 / 25.69 |  |
| 32 | 14.29 | 5.6 | 1.59129 / 60.9 |  |
| 33 | -56.23 | 28.90343 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_I | focal length of the first moving group |  | -16.42 | mm | 0.1 | printed | TABLE No. 2 in text.md |
| f_II | focal length of the second moving group |  | 26.67 | mm | 0.03 | printed | TABLE No. 2 in text.md |
| G_1 | focal length divided by the one at position 4 | position 1 | 0.094 |  | 0.0015 | printed | TABLE No. 2 in text.md |
| G_2 | focal length divided by the one at position 4 | position 2 | 0.1724 |  | 0.0015 | printed | TABLE No. 2 in text.md |
| G_3 | focal length divided by the one at position 4 | position 3 | 0.481 |  | 0.0015 | printed | TABLE No. 2 in text.md |
| G_5 | focal length divided by the one at position 4 | position 5 | 1.3346 |  | 0.0015 | printed | TABLE No. 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length runs from 10.4 to 147 mm, 14 times. This is calculated: the patent prints only
  the magnification G of the two moving groups, which is 1 at position 4. The ratios of the
  calculated focal lengths agree with all printed G, and the image stays in the same plane at all
  five positions. That proves the table.
- The patent prints e15 and h1, the distance from the moving group to the diaphragm, for five
  positions. The other two spaces follow from h1 and from the fixed sum of the three.
- The table names no unit. mm are used here.
- The printed place of the diaphragm is 3.77 mm behind surface 24, inside the glass of the last
  group. It is left out here.
- The index of the glass between surfaces 14 and 15 is printed as 1.88504. Used here: 1.85504, as
  for the same Abbe number elsewhere in the patent. With it the focal length of the group is 16.419
  (printed 16.42).
- The Abbe number 68.11 between surfaces 29 and 30 is probably 60.11. It is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
