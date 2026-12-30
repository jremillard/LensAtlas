# Zoom lens with a zoom range of 23, 24 elements

- lens: US4270848A/table-3
- source: US4270848A
- example: TABLE No. 3, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens with a very long range: a fixed group in front, two moving groups that change the size
of the picture, and a fixed group behind. The focal length changes 23 times. The patent is about the
two moving groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 29.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | e13 | e20 | e28 |
|---|---|---|---|
| 1 | 12.326 | 220.518 | 4.158 |
| 2 | 80.552 | 138.42 | 18.024 |
| 3 | 129.962 | 60.56 | 46.474 |
| 4 | 137.062 | 44.7 | 55.234 |
| 5 | 149.47 | 7.69 | 79.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 827.54 | 3.344 | 1.69402 / 54.53 |  |
| 2 | 149.09 | 0.202 | air |  |
| 3 | 144.63 | 10.115 | 1.81253 / 25.30 |  |
| 4 | 255.91 | 13.697 | air |  |
| 5 | -219.84 | 3.13 | 1.69402 / 54.53 |  |
| 6 | 31315.79 | 8.425 | air |  |
| 7 | -566.67 | 2.642 | 1.81253 / 25.30 |  |
| 8 | 183.96 | 23.443 | 1.48890 / 70.37 |  |
| 9 | -189.91 | 0.202 | air |  |
| 10 | 405.87 | 11.721 | 1.66024 / 56.89 |  |
| 11 | -282.93 | 0.107 | air |  |
| 12 | 160.57 | 14.066 | 1.66024 / 56.89 |  |
| 13 | -1992.03 | e13 | air |  |
| 14 | 95.57 | 2 | 1.74794 / 44.55 |  |
| 15 | 37.93 | 10 | air |  |
| 16 | 421.41 | 2 | 1.74794 / 44.55 |  |
| 17 | 80.24 | 9 | air |  |
| 18 | -83.81 | 2 | 1.69402 / 54.33 |  |
| 19 | 48.67 | 10 | 1.81253 / 25.30 |  |
| 20 | -645.58 | e20 | air |  |
| 21 | 335.59 | 8.33 | 1.69380 / 53.80 |  |
| 22 | -181.29 | 2.38 | 1.81253 / 25.30 |  |
| 23 | 100.35 | 15.47 | 1.69380 / 53.80 |  |
| 24 | -137 | 0.119 | air |  |
| 25 | 171.4 | 7.14 | 1.69380 / 53.80 |  |
| 26 | 2171.53 | 0.119 | air |  |
| 27 | 182.85 | 7.735 | 1.69380 / 53.80 |  |
| 28 | -2667.09 | e28 | air |  |
| 29 | infinity | 7.74 | air | stop |
| 30 | -71.52 | 2.38 | 1.69402 / 54.53 |  |
| 31 | 42.97 | 17.85 | 1.81253 / 25.30 |  |
| 32 | -230.89 | 2.38 | 1.69402 / 54.53 |  |
| 33 | -300.35 | 12.59 | air |  |
| 34 | 206.67 | 2.499 | 1.61930 / 44.19 |  |
| 35 | 96.38 | 6.951 | air |  |
| 36 | 447.2 | 1.19 | 1.73436 / 28.17 |  |
| 37 | 73.63 | 10.71 | 1.46619 / 65.56 |  |
| 38 | -72.95 | 0.25 | air |  |
| 39 | 112.18 | 1.19 | 1.81253 / 25.30 |  |
| 40 | 31.63 | 14.244 | 1.46619 / 65.56 |  |
| 41 | -57.82 | 64.85926 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_I | focal length of the first moving group |  | -38.631 | mm | 0.1 | printed | TABLE No. 3 in text.md |
| f_II | focal length of the second moving group |  | 78.466 | mm | 0.03 | printed | TABLE No. 3 in text.md |
| G_1 | focal length divided by the one at position 4 | position 1 | 0.0825 |  | 0.0015 | printed | TABLE No. 3 in text.md |
| G_2 | focal length divided by the one at position 4 | position 2 | 0.213 |  | 0.0015 | printed | TABLE No. 3 in text.md |
| G_3 | focal length divided by the one at position 4 | position 3 | 0.75 |  | 0.0015 | printed | TABLE No. 3 in text.md |
| G_5 | focal length divided by the one at position 4 | position 5 | 1.935 |  | 0.0015 | printed | TABLE No. 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length runs from 16.8 to 394 mm, 23 times. This is calculated: the patent prints only
  the magnification G of the two moving groups, which is 1 at position 4. The ratios of the
  calculated focal lengths agree with all printed G, and the image stays in the same plane at all
  five positions. That proves the table.
- The patent prints e20 and h1, the distance from the moving group to the diaphragm, for five
  positions. The other two spaces follow from h1 and from the fixed sum of the three.
- The table names no unit. mm are used here.
- The index of the glass between surfaces 5 and 6 is printed as 1.89402. Used here: 1.69402, as for
  the same Abbe number elsewhere in the patent. The first index is printed as 1.6940, without its
  last digit and without an Abbe number; 1.69402 / 54.53 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
