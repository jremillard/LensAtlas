# Zoom lens with a zoom range of 38, 27 elements

- lens: US4270848A/table-4
- source: US4270848A
- example: TABLE No. 4, in text.md
- type: zoom lens
- elements: 27
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens with a very long range: a fixed group in front, two moving groups that change the size
of the picture, and a fixed group behind. The focal length changes 38 times. It ends with the prism
block of a television camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 31.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | e13 | e20 | e30 |
|---|---|---|---|
| 1 | 1.753 | 235.032 | 3.66 |
| 2 | 91.538 | 128.56 | 20.35 |
| 3 | 126.488 | 75.35 | 38.61 |
| 4 | 140.828 | 45.42 | 54.2 |
| 5 | 154.58 | 1.08 | 84.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 626.96 | 3.326 | 1.69402 / 54.53 |  |
| 2 | 127.78 | 0.52 | air |  |
| 3 | 125.31 | 11.954 | 1.81253 / 25.30 |  |
| 4 | 230.89 | 21.31 | air |  |
| 5 | -216.17 | 3.118 | 1.69402 / 54.53 |  |
| 6 | 8547.01 | 8.212 | air |  |
| 7 | -668.45 | 2.599 | 1.81253 / 25.30 |  |
| 8 | 178.67 | 21.31 | 1.48890 / 70.37 |  |
| 9 | -195.58 | 0.208 | air |  |
| 10 | 411.88 | 13.513 | 1.64304 / 59.85 |  |
| 11 | -249.25 | 0.104 | air |  |
| 12 | 151.01 | 12.474 | 1.64304 / 59.85 |  |
| 13 | -4344.02 | e13 | air |  |
| 14 | 95.1 | 1.8 | 1.74794 / 44.55 |  |
| 15 | 35.49 | 9 | air |  |
| 16 | 379.22 | 1.8 | 1.74794 / 44.55 |  |
| 17 | 72.22 | 8.1 | air |  |
| 18 | -74.98 | 1.8 | 1.69402 / 54.53 |  |
| 19 | 43.8 | 9 | 1.81253 / 25.30 |  |
| 20 | -569.8 | e20 | air |  |
| 21 | 300.3 | 7.398 | 1.64304 / 59.85 |  |
| 22 | -183.32 | 0.1 | air |  |
| 23 | -183.32 | 2.17 | 1.81253 / 25.30 |  |
| 24 | 117.61 | 0.1 | air |  |
| 25 | 117.61 | 13.514 | 1.64304 / 59.85 |  |
| 26 | -115.22 | 0.099 | air |  |
| 27 | 146.41 | 6.708 | 1.62286 / 60.11 |  |
| 28 | -1375.52 | 0.099 | air |  |
| 29 | 142.73 | 6.116 | 1.62286 / 60.11 |  |
| 30 | 1089.56 | e30 | air |  |
| 31 | infinity | 8.94 | air | stop |
| 32 | -230.95 | 2.25 | 1.69233 / 49.35 |  |
| 33 | 31.97 | 13.5 | 1.81253 / 25.30 |  |
| 34 | 196 | 5.625 | air |  |
| 35 | -86.81 | 2.25 | 1.70448 / 29.88 |  |
| 36 | 155.04 | 8.037 | air |  |
| 37 | -107.5 | 3.6 | 1.70586 / 40.82 |  |
| 38 | -72.14 | 45 | air |  |
| 39 | -77.49 | 5.692 | 1.46619 / 65.56 |  |
| 40 | -51.66 | 0.09 | air |  |
| 41 | -123.3 | 5.692 | 1.46619 / 65.56 |  |
| 42 | -57.44 | 0.09 | air |  |
| 43 | -2100.84 | 9.54 | 1.46619 / 65.56 |  |
| 44 | -36.05 | 1.89 | 1.73692 / 51.15 |  |
| 45 | -145.5 | 1.125 | air |  |
| 46 | 79.43 | 1.8 | 1.81253 / 25.30 |  |
| 47 | 41.39 | 12.6 | 1.46619 / 65.56 |  |
| 48 | -157.83 | 5 | air |  |
| 49 | infinity | 65.2 | 1.51873 / 64.04 |  |
| 50 | infinity | 16.51491 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_I | focal length of the first moving group |  | -34.77 | mm | 0.1 | printed | TABLE No. 4 in text.md |
| f_II | focal length of the second moving group |  | 73.49 | mm | 0.03 | printed | TABLE No. 4 in text.md |
| G_1 | focal length divided by the one at position 4 | position 1 | 0.0625 |  | 0.0015 | printed | TABLE No. 4 in text.md |
| G_2 | focal length divided by the one at position 4 | position 2 | 0.223 |  | 0.0015 | printed | TABLE No. 4 in text.md |
| G_3 | focal length divided by the one at position 4 | position 3 | 0.558 |  | 0.0015 | printed | TABLE No. 4 in text.md |
| G_5 | focal length divided by the one at position 4 | position 5 | 2.343 |  | 0.0015 | printed | TABLE No. 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length runs from 16.8 to 630 mm, 38 times. This is calculated: the patent prints only
  the magnification G of the two moving groups, which is 1 at position 4. The ratios of the
  calculated focal lengths agree with all printed G, and the image stays in the same plane at all
  five positions. That proves the table.
- The patent prints e20 and h1, the distance from the moving group to the diaphragm, for five
  positions. The other two spaces follow from h1 and from the fixed sum of the three.
- The table names no unit. mm are used here.
- The index of the glass between surfaces 10 and 11 is printed as 1.84304. Used here: 1.64304, as
  for the same Abbe number elsewhere in the patent.
- The last block (65.2 mm) is the prism of a television camera that splits the colors.
- The table was read by an AI from the text of the patent and traced before it was taken.
