# Projection lens for three liquid crystal panels with a long space behind it, 48 mm

- lens: US6344929B1/projection-lens
- source: US6344929B1
- example: Projection lens in Numerical Example 1 (surfaces R14 to R38), in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The projection lens of a projector by Canon. The patent is about the lamp and the lenses that light
the panels, but it prints this lens too. Its light runs almost parallel at the panels, and the long
space behind the lens holds the prism that joins the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3741.2176 from surface 1.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.319 | 7.6 | 1.65844 | patent surface 25 |
| 2 | -328.961 | 0.4 | air | patent surface 24 |
| 3 | 142.765 | 3.1 | 1.51633 | patent surface 23 |
| 4 | 39.464 | 15.06 | air | patent surface 22 |
| 5 | -59.196 | 2.5 | 1.51633 | patent surface 21 |
| 6 | 59.195 | 9.41 | air | patent surface 20 |
| 7 | 88.26 | 4.2 | 1.7725 | patent surface 19 |
| 8 | 309.936 | 16.6 | air | patent surface 18 |
| 9 | 127.654 | 5.45 | 1.834 | patent surface 17 |
| 10 | -267.434 | 12 | air | patent surface 16 |
| 11 | 148.475 | 8.7 | 1.7725 | patent surface 15 |
| 12 | -43.472 | 2 | 1.84666 | patent surface 14 |
| 13 | -131.053 | 19.93 | air | patent surface 13 |
| 14 | -54.398 | 2 | 1.48749 | patent surface 12 |
| 15 | 54.398 | 3.2 | 1.80518 | patent surface 11 |
| 16 | 65.494 | 12.06 | air | patent surface 10 |
| 17 | -284.615 | 13.95 | 1.6968 | patent surface 9 |
| 18 | -28.685 | 2.6 | 1.80518 | patent surface 8 |
| 19 | -60.708 | 0.25 | air | patent surface 7 |
| 20 | -1068.057 | 4.6 | 1.65844 | patent surface 6 |
| 21 | -138.408 | 3.05 | air | patent surface 5 |
| 22 | 106.584 | 8.65 | 1.65844 | patent surface 4 |
| 23 | -264.695 | 5 | air | patent surface 3 |
| 24 | infinity | 45 | 1.51633 | patent surface 2, prism |
| 25 | infinity | 15.193 | air | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface | screen at the distance given above | 15.193 | mm | 0.06 | printed | Numerical Example 1, D13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table from the lamp to the screen. Here the light comes from the screen, so
  the order is turned round and all radii have the other sign.
- The patent prints no focal length and no distance of the screen. The table gives 47.70 mm. The
  object is the screen. Its distance (3741 mm) is calculated so that the paraxial image lies on the
  panel.
- Proof for the table: with this usual distance of a screen the panel lies at the printed place,
  15.193 mm behind the prism, and the light on the axis meets within 0.06 mm at F/2.5.
- The same lens is part of all numerical examples of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
