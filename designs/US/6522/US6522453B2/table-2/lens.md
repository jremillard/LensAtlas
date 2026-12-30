# Projection lens for a micromirror panel, 12 mm, table 2

- lens: US6522453B2/table-2
- source: US6522453B2
- example: Table 2, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projector with a micromirror panel (DMD), by Fuji. It is the older lens that the patent
compares its own with. Behind it stand a glass plate, a prism and the cover glass of the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number: the patent says that they are at 546.1 nm. The numbers look like those at
  the d line (1.51633 / 64.1).

## System

- Object at a distance of 858.13 from surface 1.
- Stop: surface 10.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.32 | 3 | 1.84666/23.8 | patent surface 23 |
| 2 | 34.013 | 15.39 | air | patent surface 22 |
| 3 | -167.325 | 7.2 | 1.84666/23.8 | patent surface 21 |
| 4 | -51.688 | 2.5 | 1.71300/53.9 | patent surface 20 |
| 5 | 51.688 | 7.5 | air | patent surface 19 |
| 6 | -182.549 | 10 | 1.84666/23.8 | patent surface 18 |
| 7 | -53.161 | 22.17 | air | patent surface 17 |
| 8 | -201.908 | 9.98 | 1.63854/55.4 | patent surface 16 |
| 9 | -45.267 | 40.16 | air | patent surface 15 |
| 10 | infinity | 6.3 | air | patent surface 14, stop |
| 11 | -12.96 | 2 | 1.84666/23.8 | patent surface 13 |
| 12 | 43.49 | 6.56 | 1.48749/70.4 | patent surface 12 |
| 13 | -14.009 | 0.3 | air | patent surface 11 |
| 14 | infinity | 5.3 | 1.62299/58.1 | patent surface 10 |
| 15 | -36.599 | 0.3 | air | patent surface 9 |
| 16 | 875.665 | 5.61 | 1.64769/33.8 | patent surface 8 |
| 17 | -56.103 | 0.3 | air | patent surface 7 |
| 18 | 403.22 | 5.87 | 1.71736/29.5 | patent surface 6 |
| 19 | -46.671 | 10.41 | air | patent surface 5 |
| 20 | infinity | 23 | 1.51633/64.1 | patent surface 4 |
| 21 | infinity | 2.75 | air | patent surface 3 |
| 22 | infinity | 3 | 1.51633/64.1 | patent surface 2 |
| 23 | infinity | 0 | air | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface |  | 0 | mm | 0.1 | printed | Table 2, the panel is its first surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table from the panel to the screen. Here the light comes from the screen, so
  the order is turned round and all radii have the other sign.
- The last surface is the panel itself, which touches the glass.
- The patent prints no focal length and no F-number. The table gives 12.00 mm. The proof for the
  table: the picture of the screen lies on the panel within 0.07 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
