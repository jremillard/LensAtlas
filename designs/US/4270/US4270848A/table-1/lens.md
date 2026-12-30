# Zoom lens with a zoom range of 14, 18 elements

- lens: US4270848A/table-1
- source: US4270848A
- example: TABLE No. 1, in text.md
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
- Stop: not given in the text. Use surface 23. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | e8 | e15 | e22 |
|---|---|---|---|
| 1 | 2.046 | 68.703 | 3.262 |
| 2 | 17.74 | 49.65 | 6.621 |
| 3 | 35.62 | 23.49 | 14.901 |
| 4 | 41.75 | 11.18 | 21.081 |
| 5 | 45.67 | 0.64 | 27.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.79 | 1.81253 / 25.30 |  |
| 2 | 95.29 | 0.64 | air |  |
| 3 | 94.35 | 9 | 1.62285 / 60.11 |  |
| 4 | -215.52 | 0.09 | air |  |
| 5 | 106.99 | 5 | 1.62286 / 60.11 |  |
| 6 | 313.43 | 0.09 | air |  |
| 7 | 56.54 | 5.7 | 1.62286 / 60.11 |  |
| 8 | 154.21 | e8 | air |  |
| 9 | 244.3 | 1 | 1.79196 / 47.15 |  |
| 10 | 18.4 | 6.1 | air |  |
| 11 | -150.65 | 1.4 | 1.79196 / 47.15 |  |
| 12 | 168.41 | 2.75 | air |  |
| 13 | -42.39 | 1 | 1.59129 / 60.9 |  |
| 14 | 26.77 | 3.7 | 1.85504 / 23.64 |  |
| 15 | 413.63 | e15 | air |  |
| 16 | 300 | 1.1 | 1.70448 / 20.9 |  |
| 17 | 25.76 | 5.5 | 1.66024 / 56.9 |  |
| 18 | -49.06 | 0.09 | air |  |
| 19 | 62.44 | 2.2 | 1.54398 / 73.1 |  |
| 20 | 1142.3 | 0.09 | air |  |
| 21 | 57.59 | 2.8 | 1.54396 / 73.1 |  |
| 22 | -162.6 | e22 | air |  |
| 23 | -25.55 | 1.6 | 1.59129 / 60.90 |  |
| 24 | 20.5 | 4.1 | 1.85504 / 23.64 |  |
| 25 | 1845.34 | 4.8 | air |  |
| 26 | 176.38 | 1 | 1.85504 / 23.64 |  |
| 27 | 28.71 | 3.2 | air |  |
| 28 | -266.17 | 3.7 | 1.62286 / 60.11 |  |
| 29 | -21.38 | 0.1 | air |  |
| 30 | 70.48 | 1.3 | 1.79213 / 25.7 |  |
| 31 | 14.91 | 5.6 | 1.59129 / 60.9 |  |
| 32 | -66.58 | 30.28403 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_I | focal length of the first moving group |  | -16.42 | mm | 0.1 | printed | TABLE No. 1 in text.md |
| f_II | focal length of the second moving group |  | 29.11 | mm | 0.03 | printed | TABLE No. 1 in text.md |
| G_1 | focal length divided by the one at position 4 | position 1 | 0.1135 |  | 0.0015 | printed | TABLE No. 1 in text.md |
| G_2 | focal length divided by the one at position 4 | position 2 | 0.2045 |  | 0.0015 | printed | TABLE No. 1 in text.md |
| G_3 | focal length divided by the one at position 4 | position 3 | 0.5738 |  | 0.0015 | printed | TABLE No. 1 in text.md |
| G_5 | focal length divided by the one at position 4 | position 5 | 1.6122 |  | 0.0015 | printed | TABLE No. 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length runs from 10.5 to 150 mm, 14 times. This is calculated: the patent prints only
  the magnification G of the two moving groups, which is 1 at position 4. The ratios of the
  calculated focal lengths agree with all printed G, and the image stays in the same plane at all
  five positions. That proves the table.
- The patent prints e15 and h1, the distance from the moving group to the diaphragm, for five
  positions. The other two spaces follow from h1 and from the fixed sum of the three.
- The table names no unit. mm are used here.
- The printed place of the diaphragm is 4.46 mm behind surface 23, inside the glass of the last
  group. It is left out here.
- The radius R20 is missing in the table. Used here: 1142.3 mm. It follows from the printed focal
  length 29.11 of the second moving group. With it the image stays in place within 0.03 mm at all
  positions, and all four values of G are met.
- The table was read by an AI from the text of the patent and traced before it was taken.
